-- Attach renderer-safe section labels after the production source has removed
-- editorial number prefixes. Pandoc/LaTeX then owns the printed numbering.

local function section_label(block)
  if block.t ~= "RawBlock" or block.format ~= "html" then
    return nil
  end
  return block.text:match(
    "^%s*<!%-%-%s*section%-label:%s*([%w:._-]+)%s*%-%->%s*$"
  )
end

function Blocks(blocks)
  local output = pandoc.List()
  local seen = {}
  local index = 1

  while index <= #blocks do
    local block = blocks[index]
    local following_label = nil
    if index < #blocks then
      following_label = section_label(blocks[index + 1])
    end

    if block.t == "Header" and following_label ~= nil then
      if seen[following_label] then
        error("duplicate section label: " .. following_label)
      end
      seen[following_label] = true
      block.identifier = following_label
      output:insert(block)
      index = index + 1
    elseif section_label(block) ~= nil then
      error("section-label comment must immediately follow a heading")
    else
      output:insert(block)
    end

    index = index + 1
  end

  return output
end
