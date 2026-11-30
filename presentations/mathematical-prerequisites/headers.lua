-- Unnumbered report chapters do not set running marks themselves.
local chapter = 0
function Header(el)
  if el.level == 1 and not el.classes:includes('unnumbered') then chapter = chapter + 1 end
  if FORMAT:match('latex') and el.level == 1 and el.classes:includes('unnumbered') then
    local title = pandoc.utils.stringify(el.content)
    local subtitles = {['Scope and source conventions']='Reading route and conventions',
                       ['Self-test answers']='Solutions by chapter',
                       ['Repository reading map']='Applications of the theory',
                       ['References']='Original sources'}
    return {el, pandoc.RawBlock('latex', '\\markboth{' .. title .. '}{' .. (subtitles[title] or title) .. '}')}
  end
end

-- Keep each short chapter recap with its heading and on one page.
function Blocks(blocks)
  if not FORMAT:match('latex') then return nil end
  local result = pandoc.Blocks{}
  local summary = false
  for _, block in ipairs(blocks) do
    if block.t == 'Header' and block.level == 2 and
       pandoc.utils.stringify(block.content) == 'Chapter summary' then
      result:insert(pandoc.RawBlock('latex', '\\begin{samepage}'))
      summary = true
    end
    result:insert(block)
    if summary and block.t == 'Para' then
      result:insert(pandoc.RawBlock('latex', '\\end{samepage}'))
      summary = false
    end
  end
  return result
end
