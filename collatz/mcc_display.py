"""Notebook controls and tables for the MCC lab, with lazy optional imports."""

from __future__ import annotations

import json
from collections.abc import Callable
from html import escape
from pathlib import Path
from random import Random
from typing import Any

from collatz.mcc import (
    Ideal,
    Removal,
    Row,
    classify_row,
    enumerate_ideals,
    ideal_from_residues,
    mcc_status,
    mechanism_counts,
    removals,
    test_claim,
)


def ideal_table(ideals: tuple[Ideal, ...]) -> Any:
    import pandas as pd

    return pd.DataFrame(classify_row(ideals))


def removal_table(parent: Ideal, ideals: tuple[Ideal, ...]) -> Any:
    import pandas as pd

    from collatz.mcc_theory import seam_applicable

    ids = {ideal.L: i for i, ideal in enumerate(ideals)}
    columns = [
        "child ID",
        "child word",
        "removed gaps",
        "mass",
        "mass mod D",
        "neutral",
        "corners",
        "removed bottom only",
        "retained bottom only",
        "first crossing",
        "R5 bound (if crossing, r>=2)",
        "R13 seam (if strip)",
    ]
    return pd.DataFrame(
        [
            {
                "child ID": ids[F.child.L],
                "child word": F.child.word,
                "removed gaps": tuple(sorted(F.gaps)),
                "mass": F.mass,
                "mass mod D": F.mass % parent.row.D,
                "neutral": F.neutral,
                "corners": F.corners,
                "removed bottom only": F.bottom_only,
                "retained bottom only": F.retained_bottom_only,
                "first crossing": F.first_crossing,
                "R5 bound (if crossing, r>=2)": (
                    (F.corners - 1) * F.mass < F.corners * parent.row.D if F.first_crossing and F.corners >= 2 else None
                ),
                "R13 seam (if strip)": ((F.mass - parent.row.D) % 8 != 0 if seam_applicable(parent.row) else None),
            }
            for F in removals(parent, ideals)
        ],
        columns=columns,
    )


def _polynomial(gaps: frozenset[int]) -> str:
    return " + ".join("Y" if g == 1 else f"Y^{g}" for g in sorted(gaps)) or "0"


class MCCLab:
    """Bounded exact interactive row catalog; larger persistent jobs use mcc_probe.

    Public controls are intentionally accessible for notebook customization:
    parent_picker.value is an ideal ID; child_picker.value is a descendant ID.
    """

    def __init__(self, n: int = 8, u: int = 5) -> None:
        import ipywidgets as widgets

        self._busy = False
        self._random = Random(0)
        self.random_draws = 0
        self.seed_input = widgets.IntText(value=0, description="Random seed")
        self.random_button = widgets.Button(description="Random parent", button_style="info")
        self.random_status = widgets.HTML()
        self.n_input = widgets.IntText(value=n, description="n", layout=widgets.Layout(width="150px"))
        self.u_input = widgets.IntText(value=u, description="u", layout=widgets.Layout(width="150px"))
        self.load_button = widgets.Button(description="Load row", button_style="primary")
        self.scope = widgets.HTML()
        self.error = widgets.HTML()
        self.filter_picker = widgets.Dropdown(
            description="Parents",
            options=["All", "With removals", "Exposed", "Exposed without neutral child", "Full zero", "Phase minimal"],
        )
        self.parent_picker = widgets.Dropdown(description="Parent", layout=widgets.Layout(width="95%"))
        self.child_picker = widgets.Dropdown(description="Child", layout=widgets.Layout(width="95%"))
        self.label_picker = widgets.ToggleButtons(options=["gap", "mass"], description="Cell labels")
        self.corner_limit = widgets.BoundedIntText(value=2, min=1, max=40, description="Corner bound")
        self.word_input = widgets.Text(placeholder="e.g. 11110010 (any rotation)", description="Word")
        self.word_button = widgets.Button(description="Find word")
        self.heights_input = widgets.Text(placeholder="e.g. 0,1,0,0,1", description="Residue H")
        self.heights_button = widgets.Button(description="Use heights")
        self.preset = widgets.Dropdown(
            description="Control", options=["Choose control", "OAC-R21 bottom obstruction", "TRA-S98 cap c=2"]
        )
        self.step_mode = widgets.ToggleButtons(options=["Single cell", "Next threshold"], description="Walk mode")
        self.step_picker = widgets.Dropdown(description="Next ideal", layout=widgets.Layout(width="95%"))
        self.step_button = widgets.Button(description="Take step")
        self.back_button = widgets.Button(description="Back")
        self.reset_button = widgets.Button(description="Reset walk")
        self.walk_status = widgets.HTML()
        self.path: list[Ideal] = []
        self.details = widgets.Output()
        self.figures = widgets.Output()
        self.tables = widgets.Output()
        tabs = widgets.Tab(children=[self.figures, self.tables])
        tabs.set_title(0, "Graph and geometry")
        tabs.set_title(1, "Exact tables")
        advanced = widgets.Accordion(
            children=[
                widgets.VBox(
                    [
                        self.seed_input,
                        self.label_picker,
                        widgets.HBox([self.word_input, self.word_button]),
                        widgets.HBox([self.heights_input, self.heights_button]),
                        self.child_picker,
                        self.corner_limit,
                        self.details,
                    ]
                )
            ],
            selected_index=None,
        )
        advanced.set_title(0, "Exact coordinates, overlays, and random seed")
        walk_controls = widgets.Accordion(
            children=[
                widgets.VBox(
                    [
                        self.step_mode,
                        self.step_picker,
                        widgets.HBox([self.step_button, self.back_button, self.reset_button]),
                        self.walk_status,
                    ]
                )
            ],
            selected_index=None,
        )
        walk_controls.set_title(0, "Walk through the graph")
        self.widget = widgets.VBox(
            [
                widgets.HBox([self.n_input, self.u_input, self.load_button]),
                self.scope,
                self.preset,
                self.error,
                widgets.HBox([self.filter_picker, self.random_button]),
                self.random_status,
                self.parent_picker,
                widgets.HTML(
                    "<b>Read left → right:</b> each node is a retained ideal; each gray edge removes one cell. "
                    "Branches can merge, so this is a directed acyclic graph, not a tree. "
                    "Orange marks the chosen walk; diamonds mark proper neutral descendants. Hover for exact values."
                ),
                walk_controls,
                tabs,
                advanced,
            ]
        )
        self.load_button.on_click(lambda _: self.load_row(self.n_input.value, self.u_input.value))
        self.word_button.on_click(lambda _: self.select_word(self.word_input.value))
        self.heights_button.on_click(lambda _: self.select_heights(self.heights_input.value))
        self.filter_picker.observe(lambda _: self._filter_changed(), names="value")
        self.parent_picker.observe(lambda _: self._parent_changed(), names="value")
        self.child_picker.observe(lambda _: self.render(), names="value")
        self.label_picker.observe(lambda _: self.render(), names="value")
        self.corner_limit.observe(lambda _: self.render(), names="value")
        self.preset.observe(lambda _: self.select_preset(), names="value")
        self.step_mode.observe(lambda _: self._refresh_steps(), names="value")
        self.step_button.on_click(lambda _: self.take_step())
        self.back_button.on_click(lambda _: self.back())
        self.reset_button.on_click(lambda _: self.reset_walk())
        self.random_button.on_click(lambda _: self.random_parent())
        self.seed_input.observe(lambda _: self.reset_random(), names="value")
        self.load_row(n, u)

    @property
    def parent(self) -> Ideal:
        if self.parent_picker.value is None:
            raise ValueError("No parent selected in this filter")
        return self.ideals[self.parent_picker.value]

    def load_row(self, n: int, u: int) -> None:
        try:
            row = Row(n, u)
            ideals = enumerate_ideals(row)
        except ValueError as error:
            self.error.value = f"<b>Row not loaded:</b> {escape(str(error))}. Previous row remains active."
            return
        self.row, self.ideals = row, ideals
        from collatz.mcc_theory import audit_catalog, seam_applicable

        self.audit = audit_catalog(ideals)
        if not all(item["passed"] for item in self.audit):
            raise ValueError("Theorem invariant failed; stop and inspect the exact catalog")
        self.records = classify_row(ideals)
        self.error.value = ""
        self.scope.value = (
            f"<b>Active row (n,u,z)=({row.n},{row.u},{row.z}); D={row.D}.</b> "
            f"All {len(ideals):,} legal ideals, including the empty ideal.<br>"
            f"{escape(mcc_status(self.records))}<br>"
            "<b>Scope:</b> small coprime geometry, not a cycle-scale search. "
            "ER is proved under its imported cycle hypotheses; it is not exposure for every ideal. "
            f"OAC-R13 strip test: {'applicable' if seam_applicable(row) else 'not applicable'}. "
            "Residue occupancy is a cell sequence, not a reordered physical parity word."
        )
        self._filter_changed()

    def _filter_changed(self) -> None:
        if self._busy or not hasattr(self, "records"):
            return
        filters = {
            "All": lambda r: True,
            "With removals": lambda r: r["cells"] >= 2,
            "Exposed": lambda r: r["exposed"],
            "Exposed without neutral child": lambda r: r["exposed"] and not r["neutral children"],
            "Full zero": lambda r: r["full zero"],
            "Phase minimal": lambda r: r["phase minimal"],
        }
        options = [
            (f"#{r['id']} · {r['word']} · phase {r['phase']} · {r['cells']} cells", r["id"])
            for r in self.records
            if filters[self.filter_picker.value](r)
        ]
        self._busy = True
        self.parent_picker.options = options
        self.parent_picker.disabled = not options
        self.random_button.disabled = not options
        self.parent_picker.value = options[-1][1] if options else None
        self._busy = False
        self._parent_changed()

    def reset_random(self) -> None:
        """Restart the reproducible browsing sequence; this is not a sampled probe."""
        self._random.seed(self.seed_input.value)
        self.random_draws = 0
        self.random_status.value = "Random sequence reset."

    def random_parent(self) -> None:
        """Draw uniformly from visible parents, excluding the current one when possible."""
        candidates = [index for _, index in self.parent_picker.options]
        if not candidates:
            self.random_status.value = "No parents match this filter; no random draw made."
            return
        alternatives = [index for index in candidates if index != self.parent_picker.value]
        index = self._random.choice(alternatives or candidates)
        self.random_draws += 1
        self.random_status.value = (
            f"Seed {self.seed_input.value} · draw {self.random_draws} · row ({self.row.n},{self.row.u}) · "
            f"{escape(self.filter_picker.value)} · word {self.ideals[index].word}. "
            "Uniform among matching alternatives; repeat allowed only if there is one candidate."
        )
        self.error.value = ""
        if self.parent_picker.value == index:
            self._parent_changed()
        else:
            self.parent_picker.value = index

    def _parent_changed(self) -> None:
        if self._busy:
            return
        self._busy = True
        options = [("No removal overlay", None)]
        if self.parent_picker.value is not None:
            ids = {ideal.L: i for i, ideal in enumerate(self.ideals)}
            options += [
                (
                    f"#{ids[F.child.L]} · remove mass {F.mass} · {'NEUTRAL' if F.neutral else 'nonneutral'} "
                    f"· child {F.child.word}",
                    ids[F.child.L],
                )
                for F in removals(self.parent, self.ideals)
            ]
        self.child_picker.options = options
        self.child_picker.value = None
        self.child_picker.disabled = len(options) == 1
        self.path = [self.parent] if self.parent_picker.value is not None else []
        self._busy = False
        self._refresh_steps()
        self.render()

    def select_preset(self) -> None:
        from collatz.mcc_theory import bottom_obstruction, cap_ideal

        if self.preset.value == "Choose control":
            return
        ideal = bottom_obstruction() if self.preset.value.startswith("OAC") else cap_ideal(Row(13, 8), 2)
        self.filter_picker.value = "All"
        self.load_row(ideal.row.n, ideal.row.u)
        self.n_input.value, self.u_input.value = ideal.row.n, ideal.row.u
        self.select_word(ideal.word)

    def _refresh_steps(self) -> None:
        from collatz.mcc_paths import next_steps

        if self._busy or not self.path:
            self.step_picker.options = []
            self.step_button.disabled = True
            self.walk_status.value = "No walk origin selected."
            return
        ids = {ideal.L: i for i, ideal in enumerate(self.ideals)}
        steps = next_steps(self.parent, self.path[-1], self.ideals, mode=self.step_mode.value)
        self.step_picker.options = [
            (f"#{ids[F.child.L]} · remove {sorted(F.gaps)} · mass {F.mass} · {F.corners} corners", ids[F.child.L])
            for F in steps
        ]
        self.step_picker.value = self.step_picker.options[0][1] if steps else None
        self.step_button.disabled = not steps
        self.back_button.disabled = len(self.path) < 2
        carry, defect = divmod(self.parent.mass - self.path[-1].mass, self.row.D)
        endpoint = "Neutral proper endpoint." if len(self.path) > 1 and defect == 0 else ""
        terminal = "No legal step in this mode; this does not prove absence of other branches." if not steps else ""
        self.walk_status.value = (
            f"<b>Walk:</b> {len(self.path) - 1} steps; carry m={carry}; defect e={defect}. "
            f"{endpoint} {terminal} No return is promised without an existing neutral target."
        )

    def take_step(self) -> None:
        if self.step_picker.value is None:
            return
        self.path.append(self.ideals[self.step_picker.value])
        self._refresh_steps()
        self._sync_walk_overlay()

    def _sync_walk_overlay(self) -> None:
        self._busy = True
        self.child_picker.value = self.ideals.index(self.path[-1]) if len(self.path) > 1 else None
        self._busy = False
        self.render()

    def back(self) -> None:
        if not self.path:
            return
        if len(self.path) > 1:
            self.path.pop()
        self._refresh_steps()
        self._sync_walk_overlay()

    def reset_walk(self) -> None:
        self.path = [self.parent] if self.parent_picker.value is not None else []
        self._refresh_steps()
        if self.path:
            self._sync_walk_overlay()

    def select_word(self, word: str) -> None:
        from collatz.v5_boundary import build_v5_boundary_state

        try:
            state = build_v5_boundary_state(word.strip())
            if (state.n, state.u) != (self.row.n, self.row.u):
                raise ValueError("Word belongs to another row; load its n and u first")
            index = next(i for i, ideal in enumerate(self.ideals) if ideal.L == state.L)
        except (ValueError, StopIteration) as error:
            self.error.value = f"<b>Word not selected:</b> {escape(str(error))}"
            return
        self.error.value = ""
        self.filter_picker.value = "All"
        self.parent_picker.value = index

    def select_heights(self, text: str) -> None:
        """Decode a hand-edited residue profile without silently repairing legality."""
        try:
            values = tuple(int(value.strip()) for value in text.strip().strip("[]()").split(","))
            ideal = ideal_from_residues(self.row, values)
        except ValueError as error:
            self.error.value = f"<b>Profile not selected:</b> {escape(str(error))}"
            return
        self.select_word(ideal.word)

    def render(self) -> None:
        if self._busy:
            return
        import pandas as pd
        from bokeh.io import show
        from IPython.display import HTML, display

        from collatz.mcc_plots import build_mcc_view

        for output in (self.details, self.figures, self.tables):
            output.clear_output(wait=self.parent_picker.value is not None)
        if self.parent_picker.value is None:
            with self.figures:
                display(HTML("<b>No parents match this filter.</b> An empty premise population is a vacuous check."))
            return
        parent = self.parent
        child = self.ideals[self.child_picker.value] if self.child_picker.value is not None else None
        moves = removals(parent, self.ideals)
        with self.details:
            display(
                HTML(
                    f"<b>Parent #{self.parent_picker.value}</b> · x={parent.root} · rho={parent.rho} · "
                    f"rho mod D={parent.phase} · S={parent.mass} · E={parent.exposure} · "
                    f"{'exposed' if parent.exposed else 'no-wrap'}<br>"
                    f"L={parent.L}; residue heights H={parent.H}<br>"
                    f"G<sub>I</sub>(Y)={escape(_polynomial(parent.gaps))}; "
                    f"C<sub>I</sub>(Y)=1+(Y−1)G<sub>I</sub>(Y); q={self.row.q}; "
                    f"C<sub>I</sub>(q) mod D={parent.core_residue}<br>"
                    f"Legal proper removals: {len(moves)}; neutral: {sum(F.neutral for F in moves)}. "
                    "Blue cells are retained; orange hatching marks removal; gray cells lie outside the parent."
                )
            )
            display(pd.DataFrame(mechanism_counts(moves, corner_limit=self.corner_limit.value)))
        with self.figures:
            show(build_mcc_view(parent, self.ideals, child=child, label=self.label_picker.value, path=self.path))
        with self.tables:
            from collatz.mcc_paths import walk_records

            display(HTML("<b>Representation invariants and scoped cap certificates</b>"))
            display(pd.DataFrame(self.audit))
            display(HTML("<b>Chosen nested walk (distinct from the optional child overlay)</b>"))
            display(pd.DataFrame(walk_records(self.path)))
            display(HTML("<b>Residue occupancy layers (0/1 cells, not parity bits)</b>"))
            display(
                pd.DataFrame(
                    parent.occupancy,
                    columns=[f"r={r}" for r in range(self.row.u)],
                    index=[f"h={h}" for h in range(1, len(parent.occupancy) + 1)],
                )
            )
            display(HTML("<b>All legal proper removals for the selected parent</b>"))
            display(removal_table(parent, self.ideals))
            display(HTML("<b>Full row catalog</b>"))
            display(pd.DataFrame(self.records))

    def test(
        self, *, premise: Callable[[Ideal], bool], allowed: Callable[[Removal], bool], name: str = "User claim"
    ) -> Any:
        """Return exact finite tests of a caller-defined existential claim."""
        import pandas as pd

        records = test_claim(self.ideals, premise=premise, allowed=allowed)
        print(
            f"{name}: {len(records)} applicable parents, "
            f"{sum(r['status'] != 'witnessed' for r in records)} counterexamples to this supplied claim. "
            + ("VACUOUS: no applicable parents." if not records else "Complete current row only."),
            flush=True,
        )
        return pd.DataFrame(
            records, columns=["id", "word", "phase", "full zero", "exposed", "status", "witness child", "removed gaps"]
        )

    def save_selection(self, directory: Path) -> Path:
        """Explicitly preserve selected exact coordinates and complete removal table."""
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / f"selection-{self.row.n}-{self.row.u}-{self.parent.word}.json"
        from collatz.mcc_paths import walk_records

        payload = {
            "row": {"n": self.row.n, "u": self.row.u, "D": self.row.D},
            "word": self.parent.word,
            "L": self.parent.L,
            "H": self.parent.H,
            "phase": self.parent.phase,
            "mass": self.parent.mass,
            "E": self.parent.exposure,
            "removals": removal_table(self.parent, self.ideals).to_dict(orient="records"),
            "walk": walk_records(self.path),
            "scope": "Complete single-parent spectrum; no uniform or promoted result",
        }
        with target.open("x") as handle:
            json.dump(payload, handle, indent=2)
            handle.write("\n")
        return target


class ProbePanel:
    """Prepare, explicitly launch detached, and inspect one configured probe."""

    def __init__(self, repo: Path, config: Any) -> None:
        import ipywidgets as widgets

        self.repo, self.config = repo, config
        self.config_path: Path | None = None
        self.prepare_button = widgets.Button(description="Prepare run")
        self.launch_button = widgets.Button(description="Launch detached probe", disabled=True, button_style="warning")
        self.status_button = widgets.Button(description="Read status", disabled=True)
        self.output = widgets.Output()
        self.widget = widgets.VBox(
            [
                widgets.HTML(
                    f"<b>Configured row: ({config.n},{config.u})</b> · "
                    f"max ideals={config.max_ideals:,} · max comparisons={config.max_comparisons:,} · "
                    f"wall time={config.seconds:g}s"
                ),
                widgets.HBox([self.prepare_button, self.launch_button, self.status_button]),
                self.output,
            ]
        )
        self.prepare_button.on_click(lambda _: self._action(self.prepare))
        self.launch_button.on_click(lambda _: self._action(self.launch))
        self.status_button.on_click(lambda _: self._action(self.status))

    def _action(self, function: Callable[[], None]) -> None:
        with self.output:
            self.output.clear_output(wait=True)
            try:
                function()
            except (ValueError, OSError, RuntimeError) as error:
                print(f"{type(error).__name__}: {error}")

    def prepare(self) -> None:
        from collatz.mcc_probe import prepare_probe

        self.config_path = prepare_probe(self.repo, self.config)
        self.launch_button.disabled = False
        self.status_button.disabled = False
        package = json.loads(self.config_path.read_text())
        print("Prepared, not launched.")
        print("Preregistration:", package["preregistration"])
        print("Configuration:", self.config_path)
        print("Session:", package["session"])
        print("Launch script:", self.config_path.parent / "launch.zsh")
        print("Use Launch detached probe, or the screen command in the preregistration.")

    def launch(self) -> None:
        from collatz.mcc_probe import launch_probe

        if self.config_path is None:
            raise ValueError("Prepare the run first")
        session = launch_probe(self.config_path)
        self.launch_button.disabled = True
        print("Detached session launched:", session)
        print("Read status to inspect progress; completion is not inferred from successful launch.")

    def status(self) -> None:
        if self.config_path is None:
            raise ValueError("Prepare the run first")
        output = self.config_path.parent
        checkpoint = output / "checkpoint.json"
        print(checkpoint.read_text() if checkpoint.exists() else "No checkpoint yet; prepared or starting.")
        log = output / "run.log"
        if log.exists():
            with log.open("rb") as handle:
                handle.seek(max(0, log.stat().st_size - 6000))
                print(handle.read().decode(errors="replace"))
        print("Manifest:", output / "manifest.md")
