// Preview of the single-piece Flip 5 + Xbox Controller Holder (`flip5_xbox_onepiece.stl`).
// Run `.venv/bin/python -u gaming_mount.py` first.
mode = "assembled"; // "assembled", "part_only"

color("dimgray") import("flip5_xbox_onepiece.stl");

if (mode == "assembled") {
    color("steelblue", 0.55) import("dummy_1p_phone.stl");
    color("deepskyblue", 0.75) import("dummy_1p_screen.stl");
    color("crimson") import("dummy_1p_buttons.stl");
    color("black", 0.50) import("dummy_1p_ctrl.stl");
    color("limegreen", 0.8) {
        import("dummy_1p_ctrl_usbc.stl");
        import("dummy_1p_ctrl_jack.stl");
    }
}
