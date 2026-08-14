-- Global equation numbering for LaTeX/PDF manuscript builds.
-- The equation counter is independent of section and named-result counters.
--
-- A label may remain inside a math fence for backward compatibility, or it may
-- follow the fence in a renderer-safe HTML comment:
--
--   <!-- equation-label: eq:example -->

local function equation_label(block)
  if block.t ~= "RawBlock" or block.format ~= "html" then
    return nil
  end

  return block.text:match(
    "^%s*<!%-%-%s*equation%-label:%s*([%w:._-]+)%s*%-%->%s*$"
  )
end

local function numbered_equation(block, label)
  local body = block.text
  if label ~= nil then
    if body:match("\\label%s*{") then
      error("a math block cannot have both internal and comment equation labels")
    end
    body = body .. "\n\\label{" .. label .. "}"
  end

  return pandoc.RawBlock(
    "latex",
    "\\begin{equation}\n" .. body .. "\n\\end{equation}"
  )
end

function Blocks(blocks)
  if not FORMAT:match("latex") then
    error("equation numbering supports LaTeX output only")
  end

  local output = pandoc.List()
  local index = 1

  while index <= #blocks do
    local block = blocks[index]
    local following_label = nil
    if index < #blocks then
      following_label = equation_label(blocks[index + 1])
    end

    if block.t == "CodeBlock" and block.classes:includes("math") then
      if block.classes:includes("unnumbered") then
        if following_label ~= nil then
          error("an unnumbered math block cannot have an equation label")
        end
        output:insert(pandoc.Para({ pandoc.Math("DisplayMath", block.text) }))
      else
        output:insert(numbered_equation(block, following_label))
        if following_label ~= nil then
          index = index + 1
        end
      end
    elseif equation_label(block) ~= nil then
      error("equation-label comment must immediately follow a math block")
    else
      output:insert(block)
    end

    index = index + 1
  end

  return output
end
