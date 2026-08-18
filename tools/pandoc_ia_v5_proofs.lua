-- Convert renderer-friendly Markdown proof markers to amsthm proof blocks.

function Strong(element)
  if pandoc.utils.stringify(element.content) == "Proof." then
    return pandoc.RawInline("latex", "\\begin{proof}")
  end
end

function Str(element)
  if element.text == "∎" then
    return pandoc.RawInline("latex", "\\end{proof}")
  end
end
