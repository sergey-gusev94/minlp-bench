local function code_part(text)
  if text == '' then return '' end
  local delim = nil
  for _, d in ipairs({'|', '!', '+', '~', ';'}) do
    if not string.find(text, d, 1, true) then delim = d; break end
  end
  if not delim then error('No safe path delimiter for inline source code') end
  return '\\path' .. delim .. text .. delim
end
function Code(el)
  local start = 1
  local out = ''
  while true do
    local p = string.find(el.text, '–', start, true)
    if not p then out = out .. code_part(string.sub(el.text, start)); break end
    out = out .. code_part(string.sub(el.text, start, p-1)) .. '\\texttt{\\textendash{}}\\allowbreak{}'
    start = p + #'–'
  end
  return pandoc.RawInline('latex', out)
end
function Header(el)
  if el.level == 1 then
    local f = assert(io.open('/home/sgusev/work/minlp-theory-speed-20261030/discopt-minimal-correction-integration-20261031/publication-note.tex', 'r'))
    local note = f:read('*a'); f:close()
    return {el, pandoc.RawBlock('latex', note)}
  end
end
function Str(el)
  if not string.find(el.text, '/', 1, true) then return nil end
  local out = {}
  local start = 1
  while true do
    local p = string.find(el.text, '/', start, true)
    if not p then
      if start <= #el.text then table.insert(out, pandoc.Str(string.sub(el.text, start))) end
      break
    end
    table.insert(out, pandoc.Str(string.sub(el.text, start, p)))
    table.insert(out, pandoc.RawInline('latex', '\\allowbreak{}'))
    start = p + 1
  end
  return out
end
