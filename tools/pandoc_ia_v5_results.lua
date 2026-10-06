-- Render introductory and body result Divs with one automatic shared counter.

local function latex_escape(text)
  local replacements = {
    ["\\"] = "\\textbackslash{}",
    ["{"] = "\\{",
    ["}"] = "\\}",
    ["#"] = "\\#",
    ["$"] = "\\$",
    ["%"] = "\\%",
    ["&"] = "\\&",
    ["_"] = "\\_",
    ["^"] = "\\textasciicircum{}",
    ["~"] = "\\textasciitilde{}",
  }
  return (text:gsub("[\\{}#$%%&_~^]", replacements))
end

local function latex_title(text)
  local references = {}
  local protected = text:gsub("\\ref{([%w:._%-]+)}", function(label)
    references[#references + 1] = "\\ref{" .. label .. "}"
    return "@@RESULTREF" .. #references .. "@@"
  end)
  protected = latex_escape(protected)
  for index, reference in ipairs(references) do
    protected = protected:gsub("@@RESULTREF" .. index .. "@@", reference, 1)
  end
  return protected
end

function Div(element)
  local is_main = element.classes:includes("mainresult")
  local is_body = element.classes:includes("bodyresult")
  if not is_main and not is_body then
    return nil
  end
  if not FORMAT:match("latex") then
    return nil
  end

  local result_type = element.attributes["result-type"] or "Theorem"
  local title = element.attributes["title"] or ""
  local label = element.identifier
  if label == "" then
    error("mainresult block requires an identifier")
  end

  local output = pandoc.List()
  local environment = is_main and "mainresult" or "bodyresult"
  output:insert(pandoc.RawBlock("latex", "\\begin{" .. environment .. "}"))
  output:insert(pandoc.RawBlock(
    "latex",
    "\\resultheading{" .. latex_escape(result_type) .. "}{" ..
      latex_title(title) .. "}{" .. label .. "}"
  ))
  output:extend(element.content)
  output:insert(pandoc.RawBlock("latex", "\\end{" .. environment .. "}"))
  return output
end
