-- Global equation numbering for LaTeX/PDF manuscript builds.
-- The equation counter is independent of section and named-result counters.

function CodeBlock(block)
  if not block.classes:includes("math") then
    return nil
  end

  if block.classes:includes("unnumbered") then
    return pandoc.Para({ pandoc.Math("DisplayMath", block.text) })
  end

  if not FORMAT:match("latex") then
    error("equation numbering supports LaTeX output only")
  end

  return pandoc.RawBlock(
    "latex",
    "\\begin{equation}\n" .. block.text .. "\n\\end{equation}"
  )
end
