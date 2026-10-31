function Code(el)
  local delim = nil
  for _, d in ipairs({'|', '!', '+', '~', ';'}) do
    if not string.find(el.text, d, 1, true) then delim = d; break end
  end
  if not delim then error('No safe path delimiter for inline source code') end
  return pandoc.RawInline('latex', '\\path' .. delim .. el.text .. delim)
end
function Header(el)
  if el.level == 1 then
    local f = assert(io.open('/home/sgusev/work/minlp-theory-speed-20261030/discopt-minimal-correction-integration-20261031/publication-note.tex', 'r'))
    local note = f:read('*a'); f:close()
    return {el, pandoc.RawBlock('latex', note)}
  end
end
