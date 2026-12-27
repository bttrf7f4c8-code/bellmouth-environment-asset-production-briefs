"""python design/S_progression_schemas/test_check.py          Damaged data must be found."""
import copy, os, sys, unittest
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check as C
D = C.load(os.path.join(C.HERE, "examples"))


class Find(unittest.TestCase):
    def broken(s, change): d = copy.deepcopy(D); change({x["id"]: x for k in C.KINDS for x in d[k]}, d); return [n for n, ok, _ in C.check(d) if not ok]
    def test_examples_pass(s): s.assertEqual([c for c in C.check(D) if not c[1]], [])
    def test_unknown_field(s): s.assertIn("files follow the schemas", s.broken(lambda i, d: i["mat.reed"].update(price=3)))
    def test_wrong_type(s): s.assertIn("files follow the schemas", s.broken(lambda i, d: i["item.plank"].update(stack=True)))
    def test_missing_reference(s): s.assertIn("every reference exists", s.broken(lambda i, d: i["plan.rope"]["needs"][0].update(id="mat.moon_dust")))
    def test_double_name(s): s.assertIn("every name is used once", s.broken(lambda i, d: d["item"].append(copy.deepcopy(d["item"][0]))))
    def test_circle(s): s.assertIn("everything can be reached with empty hands at the start", s.broken(lambda i, d: i["mat.flax"].update(tool="item.canvas")))          # canvas is made of flax only
    def test_a_reward_opens_a_circle(s): s.assertEqual([], s.broken(lambda i, d: i["mat.reed"].update(tool="item.sickle")))          # rope is also a reward, so nobody is stuck
    def test_order_of_steps(s): s.assertIn("settlement steps can be built in order", s.broken(lambda i, d: i["up.camp"].update(after=["up.hall"])))
    def test_two_players_needed(s): s.assertIn("files follow the schemas", s.broken(lambda i, d: i["job.salt_run"]["players"].update(min=2)))
    def test_money(s): s.assertIn("no money, prices or chance rewards", s.broken(lambda i, d: i["rew.sail_colour"].update(text="Costs 5 gold")))
    def test_spoiler(s): s.assertIn("no plot words", s.broken(lambda i, d: i["job.lamp_round"].update(title="The Tenth lamp")))
    def test_standing_that_locks_out(s): s.assertIn("steps of standing rise and never lock a player out", s.broken(lambda i, d: i["inst.growers"]["steps"][0].update(at=50)))


if __name__ == "__main__": unittest.main()
