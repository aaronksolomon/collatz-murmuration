-- Render the redesigned abstract Div as the publication abstract block.

function Div(element)
  if not element.classes:includes("abstractblock") then
    return nil
  end
  if not FORMAT:match("latex") then
    return nil
  end

  local output = pandoc.List()
  output:insert(pandoc.RawBlock("latex", "\\begin{abstractblock}"))
  output:extend(element.content)
  output:insert(pandoc.RawBlock("latex", "\\end{abstractblock}"))
  return output
end
