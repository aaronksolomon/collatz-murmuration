function CodeBlock(element)
  if element.classes:includes("math") then
    return pandoc.Para({ pandoc.Math("DisplayMath", element.text) })
  end
end

function Str(element)
  if element.text == "∎" then
    return pandoc.RawInline("latex", "\\ensuremath{\\square}")
  end
end
