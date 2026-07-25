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
