-- Attach renderer-safe section-label comments to the preceding heading.

local function section_label(block)
  if block.t ~= "RawBlock" or block.format ~= "html" then
    return nil
  end

  return block.text:match(
    "^%s*<!%-%-%s*section%-label:%s*([%w:._-]+)%s*%-%->%s*$"
  )
end

local function printed_number(header)
  local text = pandoc.utils.stringify(header.content)
  return text:match("^%s*(%d+[%d%.]*)%.%s+")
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
      if FORMAT:match("latex") then
        local number = printed_number(block)
        if number == nil then
          error("a labeled manuscript heading must begin with its printed number")
        end
        block.identifier = ""
        output:insert(block)
        output:insert(pandoc.RawBlock(
          "latex",
          "\\makeatletter\\def\\@currentlabel{" .. number ..
            "}\\phantomsection\\label{" .. following_label .. "}\\makeatother"
        ))
      else
        block.identifier = following_label
        output:insert(block)
      end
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
