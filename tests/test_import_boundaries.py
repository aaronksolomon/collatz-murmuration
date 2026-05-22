import subprocess
import sys
import textwrap


def run_import_probe(imports: str, forbidden_modules: tuple[str, ...]) -> set[str]:
    probe = textwrap.dedent(
        f"""
        import sys

        {imports}

        forbidden = {forbidden_modules!r}
        loaded = [
            name
            for name in forbidden
            if name in sys.modules
            or any(module_name.startswith(name + ".") for module_name in sys.modules)
        ]
        print("\\n".join(loaded))
        """
    )
    completed = subprocess.run(
        [sys.executable, "-c", probe],
        check=True,
        capture_output=True,
        text=True,
    )
    return {line for line in completed.stdout.splitlines() if line}


def test_core_modules_do_not_import_display_or_plotting_dependencies() -> None:
    loaded = run_import_probe(
        """
        import collatz.bridge_analysis
        import collatz.coll_sequence
        import collatz.cycle_bounds
        import collatz.cycles
        import collatz.maps
        import collatz.math_utils
        """,
        (
            "IPython",
            "bokeh",
            "matplotlib",
            "rich",
            "collatz.display_utils",
            "collatz.plot_utils",
        ),
    )

    assert loaded == set()


def test_transition_modules_keep_optional_display_imports_lazy() -> None:
    loaded = run_import_probe(
        """
        import collatz.coll_functions
        import collatz.colorint
        import collatz.coset
        import collatz.ctree
        import collatz.display_utils
        """,
        (
            "IPython",
            "bokeh",
            "matplotlib",
            "rich",
            "collatz.plot_utils",
        ),
    )

    assert loaded == set()
