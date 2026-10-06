from tools.unwrap_markdown import unwrap_markdown


def test_unwraps_prose_and_list_continuations() -> None:
    source = """# Heading

Wrapped prose
continues here.

- First item
  continues here.
- Second item.
"""
    expected = """# Heading

Wrapped prose continues here.

- First item continues here.
- Second item.
"""
    assert unwrap_markdown(source) == expected


def test_preserves_fences_tables_and_hard_breaks() -> None:
    source = """Before
the fence.

```math
x =
y.
```

| A | B |
|---|---|
| x | y |

Hard break.  
Next line.
"""
    expected = """Before the fence.

```math
x =
y.
```

| A | B |
|---|---|
| x | y |

Hard break.  
Next line.
"""
    assert unwrap_markdown(source) == expected


def test_preserves_packet_metadata_fields() -> None:
    source = """# Packet

Status: task-neutral standalone
research-state packet
Current through: 2026-07-30
Named-result boundary: IA-R1--IA-R9
and CTF-R1--CTF-R14a

Scope: proved state and
closed routes.
"""
    expected = """# Packet

Status: task-neutral standalone research-state packet
Current through: 2026-07-30
Named-result boundary: IA-R1--IA-R9 and CTF-R1--CTF-R14a

Scope: proved state and closed routes.
"""
    assert unwrap_markdown(source) == expected


def test_preserves_nested_list_continuation_after_fence() -> None:
    source = """1. An item with a display

   ```math
   x=y.
   ```

   Continued prose remains
   inside the numbered item.

2. The next item.
"""
    expected = """1. An item with a display

   ```math
   x=y.
   ```

   Continued prose remains inside the numbered item.

2. The next item.
"""
    assert unwrap_markdown(source) == expected
