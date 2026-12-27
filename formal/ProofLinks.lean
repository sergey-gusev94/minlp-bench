import Minlp
import Lean.Elab.Command
import Lean.DeclarationRange

/-! Print source locations of public theorems for the Supplement C link check. -/

open Lean in
run_cmd do
  let env ← getEnv
  for name in env.header.moduleNames, data in env.header.moduleData do
    if (`Minlp).isPrefixOf name then
      for decl in data.constNames do
        if isPrivateName decl then continue
        if let some (.thmInfo _) := env.find? decl then
          if let some loc ← findDeclarationRanges? decl then
            IO.println s!"{name}\t{loc.selectionRange.pos.line}\t{decl}"
