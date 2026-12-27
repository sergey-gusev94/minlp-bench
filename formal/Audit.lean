import Minlp
import Lean.Elab.Command
import Lean.Util.CollectAxioms

/-!
Check the transitive axiom dependencies of every declaration in this library,
including private lemmas. Also catch files omitted from the root imports.
Run with `lake env lean Audit.lean` after building the library.
-/

open Lean in
run_cmd do
  let env ← getEnv
  for entry in ← System.FilePath.readDir "Minlp" do
    if entry.path.extension == some "lean" then
      let name := Name.str `Minlp entry.path.fileStem.get!
      unless env.header.moduleNames.contains name do
        throwError "Missing import for {name}"
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  let mut count : Nat := 0
  for name in env.header.moduleNames, data in env.header.moduleData do
    if (`Minlp).isPrefixOf name then
      for decl in data.constNames do
        for ax in ← collectAxioms decl do
          unless allowed.contains ax do
            throwError "{decl} depends on {ax}"
      if name != `Minlp then count := count + 1
  logInfo m!"Checked axiom dependencies in {count} modules."
