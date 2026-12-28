import Std.Tactic.BVDecide.LRAT.Checker
import Std.Tactic.BVDecide.LRAT.Parser
import Std.Tactic.BVDecide.Reflect

/-! Runs the LRAT checker of Lean core (`Std.Tactic.BVDecide.Reflect.verifyCert`, proved sound
in core as `Reflect.verifyCert_correct`: if it returns true, the CNF is unsatisfiable) on a
DIMACS file and an LRAT file (text or binary). Trusted: this DIMACS reader (below) and the
compiled code. -/

open Std.Sat Std.Tactic.BVDecide

def clauseOfInts (xs : List Int) : CNF.Clause Nat :=
  CNF.Clause.ofLiterals (xs.map fun i => (i.natAbs - 1, decide (0 < i)))

def parseDimacs (s : String) : CNF Nat := Id.run do
  let mut cls : Array (CNF.Clause Nat) := #[]
  let mut cur : List Int := []
  for line in s.splitOn "\n" do
    let line := line.trimAscii.toString
    if line.isEmpty || line.startsWith "c" || line.startsWith "p" then continue
    for tok in line.split (fun c => c == ' ' || c == '\t') do
      let tok := tok.toString
      if tok.isEmpty then continue
      match tok.toInt? with
      | some 0 => cls := cls.push (clauseOfInts cur.reverse); cur := []
      | some i => cur := i :: cur
      | none => pure ()
  return ⟨cls⟩

def main (args : List String) : IO UInt32 := do
  match args with
  | [cnfPath, lratPath] =>
    let cnf ← IO.FS.readFile cnfPath
    let lrat ← IO.FS.readBinFile lratPath
    let lratStr := String.fromUTF8! lrat
    let f := parseDimacs cnf
    IO.println s!"clauses {f.clauses.size}"
    let ok := Reflect.verifyCert f lratStr
    IO.println (if ok then "s VERIFIED (Lean core LRAT checker)" else "s NOT VERIFIED")
    return (if ok then 0 else 1)
  | _ => IO.println "usage: lratcheck CNF LRAT"; return 2
