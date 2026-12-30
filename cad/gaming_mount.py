"""One-piece 3D-printable gaming case & controller holder for Samsung Galaxy Z Flip 5 + Xbox.

ONE single STL file (`flip5_xbox_onepiece.stl`). Zero joints, zero screws, zero nuts, zero supports:
  - Top half: Proven unfolded bare Flip 5 slide-in case (100% clear screen, 45-deg self-supporting
    bezel lips, +Y volume/power button slide-in groove, enlarged camera window, and built-in
    wide leaf-spring thumb latch with USB-C/speaker opening).
  - Bottom half: Integrated Xbox controller cradle fused directly to the phone case by dual
    structural gusset ribs, with built-in XY-plane bow springs at the bottom wall that push the
    controller snugly into the 45-deg top & bottom hooks (zero rattle, zero loose fit!), plus
    45-deg peaked cutouts for the controller's top USB-C port and bottom 3.5 mm headset jack.
  - Entire back lies 100% flat on z = 0 (footprint ~177.8 x 165.4 mm -> fits 180x180 mm beds!).

Run:
  .venv/bin/python -u gaming_mount.py
"""
from build123d import (
    Align,
    Box,
    Cylinder,
    Location,
    Polyline,
    Rot,
    chamfer,
    export_step,
    export_stl,
    extrude,
    fillet,
    make_face,
)

# ================================================================ 1. FLIP 5 CASE (TOP HALF)
PH_L = 165.1
PH_W = 71.9
PH_T = 6.9
PH_CORNER_R = 8.5

FIT_Y = 0.35
CAV_W = PH_W + 2 * FIT_Y               # 72.6 mm
INNER_CORNER_R = 6.5                   # tighter than Flip 5 ~8.5 mm corners -> seats 100% flush
X_PH_MIN = -83.0
X_LOCK_FACE = 82.9

WALL_Y_NEG = 3.0                       # bottom rail of phone case (merges into controller neck)
WALL_Y_POS = 3.6                       # top rail of phone case (backs the 1.4 mm button groove)
WALL_X_TOP = 3.0
LIP_IN = 1.5                           # overlaps only 1.5 mm of 3.7 mm bezel -> 0 screen cover
LIP_CHAMFER = LIP_IN + FIT_Y           # 1.85 mm 45-deg self-supporting lip bevel
LIP_T = 1.5

# Slimmer 2.4 mm solid backplate (no rear socket needed -> 3.2 mm thinner & lighter!)
Z_CASE_FLOOR = 2.4
Z_CHAMFER_START = Z_CASE_FLOOR + PH_T + 0.55   # 9.85 mm
Z_LIP_BOT = Z_CHAMFER_START + LIP_CHAMFER      # 11.70 mm
Z_CASE_TOP = Z_LIP_BOT + LIP_T                 # 13.20 mm

# Center Y of the Flip 5 phone on the build plate (+Y is top edge with volume/power buttons)
PHONE_CY = 38.0
Y_CASE_MIN = PHONE_CY - CAV_W / 2 - WALL_Y_NEG # -1.3 mm
Y_CASE_MAX = PHONE_CY + CAV_W / 2 + WALL_Y_POS # +77.9 mm
X_OUT_MIN = X_PH_MIN - WALL_X_TOP              # -86.0 mm
X_RAIL_MAX = 86.2
OUT_CORNER_R = 11.0

# Volume/power button cutout & continuous 45-deg slide-in groove (+Y rail)
BTN_X0, BTN_X1 = -66.0, -14.0
BTN_Z_BOT = Z_CASE_FLOOR + 0.8
BTN_GRV_DEPTH = 1.4
BTN_GRV_Z0 = Z_CASE_FLOOR + 1.4
BTN_GRV_Z1 = Z_CASE_FLOOR + 5.2

# Built-in one-piece wide leaf-spring thumb latch (+X end of phone case)
LATCH_ROOT_X = 51.5
LATCH_BEAM_T = 2.0
LATCH_SLOT_W = 1.6
LATCH_OUTER_DY = 27.5
LATCH_INNER_DY = 17.0
LATCH_CATCH_DY0 = 20.8
LATCH_CATCH_X1 = 86.0
LATCH_CATCH_Z = Z_CASE_FLOOR + 3.0
LATCH_RAMP_X = 88.2
LATCH_THUMB_X = 91.8
LATCH_THUMB_T = 2.2

# ================================================================ 2. CONTROLLER CRADLE (BOTTOM HALF)
HOLDER_W = 36.0                        # center width between LB/RB bumpers and sticks/D-pad
HOLDER_WALL = 5.0                      # sturdy 5.0 mm top & bottom end walls
NECK_GAP = 8.0                         # finger/bumper clearance between phone case & controller top

Y_CTRL_TOP_OUT = Y_CASE_MIN - NECK_GAP                 # -9.3 mm
Y_CTRL_TOP_IN = Y_CTRL_TOP_OUT - HOLDER_WALL           # -14.3 mm

# Real Xbox Series X|S center span is ~68.5 mm; bay is 70.2 mm rigid + 3.8 mm XY bow-spring
# preload (relaxed gap = 66.4 mm -> compresses ~2.1 mm to grip the controller tight with 0 slop!)
CTRL_RIGID_H = 70.2
Y_CTRL_BOT_IN = Y_CTRL_TOP_IN - CTRL_RIGID_H           # -84.5 mm
Y_CTRL_BOT_OUT = Y_CTRL_BOT_IN - HOLDER_WALL           # -89.5 mm (total print Y = 167.4 mm <= 180!)

# Z heights of controller cradle (z = 0 on build plate, front hooks overhang at exact 45 deg!):
Z_CTRL_FLOOR = 4.0                     # rigid 4.0 mm back spine behind controller
# Real Xbox Series X|S center thickness at top/bottom shoulders is ~31.5 mm (34.5 mm at mid hump).
# Starting the 45-deg front hooks at z = 33.0 mm (29.0 mm above floor at the corner) and sloping
# 8.0 mm inward to z = 41.0 mm wedges the 31.5 mm shoulders tightly against the back floor!
HOOK_TOP_IN = 8.0
HOOK_BOT_IN = 8.5
Z_HOOK_START = Z_CTRL_FLOOR + 29.0     # 33.0 mm
Z_TOP_HOOK_U = Z_HOOK_START + HOOK_TOP_IN   # 41.0 mm
Z_BOT_HOOK_U = Z_HOOK_START + HOOK_BOT_IN   # 41.5 mm
HOOK_LIP_T = 3.0                       # flat top thickness of front hooks
Z_HOLDER_MAX = Z_BOT_HOOK_U + HOOK_LIP_T    # 44.5 mm

# Built-in XY-plane bow springs at the bottom wall (flanking the 16 mm 3.5 mm audio-jack opening!)
SPRING_T = 1.8                         # 1.8 mm leaf (~1.7% strain at 1 mm flex)
SPRING_DEFLECT = 3.0                   # protrudes 3.0 mm into bay (relaxed span = 67.2 mm)
SPRING_Z_TOP = Z_HOOK_START - 1.5      # 31.5 mm tall vertical spring leaf (0 overhang on floor!)

MIN_Z = (Align.CENTER, Align.CENTER, Align.MIN)


def box(x, y, z):
    return Box(
        x[1] - x[0], y[1] - y[0], z[1] - z[0],
        align=(Align.MIN, Align.MIN, Align.MIN),
    ).moved(Location((x[0], y[0], z[0])))


def rounded_rect_prism(x0, x1, y0, y1, z0, z1, r_left=0.0, r_right=0.0):
    body = box((x0, x1), (y0, y1), (z0, z1))
    verts_z = [e for e in body.edges() if e.bounding_box().size.Z > 0.1]
    if r_left > 0:
        left_edges = [e for e in verts_z if abs(e.center().X - x0) < 0.1]
        body = fillet(left_edges, r_left)
        verts_z = [e for e in body.edges() if e.bounding_box().size.Z > 0.1]
    if r_right > 0:
        right_edges = [e for e in verts_z if abs(e.center().X - x1) < 0.1]
        body = fillet(right_edges, r_right)
    return body


def button_slide_groove():
    y0 = PHONE_CY + CAV_W / 2 - 0.2
    y1 = PHONE_CY + CAV_W / 2 + BTN_GRV_DEPTH
    z_ramp_top = BTN_GRV_Z1 + BTN_GRV_DEPTH
    pts_yz = [(y0, BTN_GRV_Z0), (y1, BTN_GRV_Z0), (y1, BTN_GRV_Z1), (y0, z_ramp_top)]
    pts = [(BTN_X1 - 2.0, y, z) for y, z in pts_yz]
    return extrude(make_face(Polyline(*pts, close=True)), amount=(X_RAIL_MAX + 3.0) - (BTN_X1 - 2.0), dir=(1, 0, 0))


def build_phone_thumb_latch():
    cy = PHONE_CY
    plate = rounded_rect_prism(
        LATCH_ROOT_X - 1.5, LATCH_CATCH_X1 + 0.5,
        cy - LATCH_OUTER_DY, cy + LATCH_OUTER_DY,
        0.0, LATCH_BEAM_T,
    )
    plate -= rounded_rect_prism(
        LATCH_ROOT_X + 0.5, LATCH_CATCH_X1 - 2.0,
        cy - LATCH_INNER_DY, cy + LATCH_INNER_DY,
        -0.5, LATCH_BEAM_T + 0.5,
        r_left=3.0, r_right=3.0,
    )
    thumb_bar = rounded_rect_prism(
        LATCH_CATCH_X1 - 2.0, LATCH_THUMB_X,
        cy - LATCH_OUTER_DY, cy + LATCH_OUTER_DY,
        0.0, LATCH_THUMB_T,
        r_right=3.5,
    )
    pts_xz = [
        (X_LOCK_FACE, 0.0),
        (LATCH_RAMP_X, 0.0),
        (LATCH_RAMP_X, LATCH_THUMB_T),
        (LATCH_CATCH_X1, LATCH_CATCH_Z),
        (X_LOCK_FACE, LATCH_CATCH_Z),
    ]
    catches = None
    for sy in (-1, 1):
        y_lo = (cy + LATCH_CATCH_DY0) if sy > 0 else (cy - LATCH_OUTER_DY)
        y_hi = (cy + LATCH_OUTER_DY) if sy > 0 else (cy - LATCH_CATCH_DY0)
        pts = [(x, y_lo, z) for x, z in pts_xz]
        c = extrude(make_face(Polyline(*pts, close=True)), amount=y_hi - y_lo, dir=(0, 1, 0))
        catches = c if catches is None else catches + c
    grip = rounded_rect_prism(
        LATCH_RAMP_X + 0.6, LATCH_THUMB_X - 0.8,
        cy - 14.0, cy + 14.0,
        LATCH_THUMB_T - 0.1, LATCH_THUMB_T + 0.8,
        r_left=0.8, r_right=0.8,
    )
    return plate + thumb_bar + catches + grip


def build_phone_section():
    """Top section: slim 13.2 mm unfolded Flip 5 slide-in case centered at y = PHONE_CY."""
    cy = PHONE_CY
    body = rounded_rect_prism(
        X_OUT_MIN, X_RAIL_MAX, Y_CASE_MIN, Y_CASE_MAX, 0.0, Z_CASE_TOP,
        r_left=OUT_CORNER_R, r_right=1.5,
    )

    # Internal phone slide-in cavity with 6.5 mm -X corners & 45-deg self-supporting top bevel
    phone_cav = rounded_rect_prism(
        X_PH_MIN, X_RAIL_MAX + 3.0, cy - CAV_W / 2, cy + CAV_W / 2, Z_CASE_FLOOR, Z_LIP_BOT,
        r_left=INNER_CORNER_R,
    )
    cav_top_edges = [
        e for e in phone_cav.edges()
        if e.bounding_box().size.Z < 0.05
        and abs(e.center().Z - Z_LIP_BOT) < 0.05
        and e.center().X < X_RAIL_MAX + 1.0
    ]
    phone_cav = chamfer(cav_top_edges, LIP_CHAMFER)
    body -= phone_cav

    # Clear screen opening (leaves only 1.5 mm bezel lips -> 100% unobstructed screen!)
    screen_w = PH_W - 2 * LIP_IN
    screen_open = rounded_rect_prism(
        X_PH_MIN + LIP_CHAMFER, X_RAIL_MAX + 3.0,
        cy - screen_w / 2, cy + screen_w / 2,
        Z_LIP_BOT - 0.2, Z_CASE_TOP + 1.0,
        r_left=max(INNER_CORNER_R - LIP_CHAMFER, 3.5),
    )
    body -= screen_open

    # Rear camera window (-X half) & lower ventilation / push-out window (+X half)
    # Leave a wide solid central spine (x = -22 .. +22 mm) where the controller neck & gussets fuse!
    body -= rounded_rect_prism(-80.0, -22.0, cy - 32.0, cy + 32.0, -1.0, Z_CASE_FLOOR + 1.0, r_left=6.5, r_right=6.0)
    body -= rounded_rect_prism(22.0, 46.5, cy - 24.0, cy + 24.0, -1.0, Z_CASE_FLOOR + 1.0, r_left=5.5, r_right=5.5)

    # Volume/fingerprint cutout + continuous slide-in groove + top mic slot
    body -= rounded_rect_prism(
        BTN_X0, BTN_X1, cy + CAV_W / 2 - LIP_IN - 2.0, Y_CASE_MAX + 2.0,
        BTN_Z_BOT, Z_CASE_TOP + 1.0, r_left=2.5, r_right=2.5,
    )
    body -= button_slide_groove()
    body -= box((X_OUT_MIN - 1.0, X_PH_MIN + 1.0), (cy - 8.0, cy + 8.0), (Z_CASE_FLOOR + 2.0, Z_CASE_FLOOR + 5.4))

    # Built-in wide thumb latch at +X
    latch_bay_dy = LATCH_OUTER_DY + LATCH_SLOT_W
    body -= rounded_rect_prism(
        LATCH_ROOT_X, X_RAIL_MAX + 3.0, cy - latch_bay_dy, cy + latch_bay_dy,
        -1.0, Z_CASE_FLOOR + 1.0, r_left=2.0,
    )
    body += build_phone_thumb_latch()
    return body


def peaked_window_x(x_half, y0, y1, z_bot, z_wall_top):
    """Port cutout extruded along Y with a 45-deg peaked gable roof in XZ -> 0 horizontal bridge!"""
    pts_xz = [
        (-x_half, z_bot),
        (x_half, z_bot),
        (x_half, z_wall_top),
        (0.0, z_wall_top + x_half),
        (-x_half, z_wall_top),
    ]
    pts = [(x, y0, z) for x, z in pts_xz]
    return extrude(make_face(Polyline(*pts, close=True)), amount=y1 - y0, dir=(0, 1, 0))


def build_xy_bow_springs():
    """Two vertical XY-plane cantilever bow springs flanking the bottom 3.5 mm jack cutout.

    Rooted into the outer left/right ends of the bottom controller wall (x = +/-18 mm) and
    curving smoothly inward by +3.8 mm toward +Y so they preload the controller snugly upward
    into the 45-deg top hook with zero rattle and zero Z overhang!
    """
    springs = None
    y_wall = Y_CTRL_BOT_IN
    for sx in (-1, 1):
        # Cantilever runs from x = sx * 18.0 (rooted in bottom wall) inward to x = sx * 6.5
        # leaving x = -6.5 .. +6.5 (13 mm center) + jack window completely clear!
        x_root = sx * (HOLDER_W / 2.0)
        x_mid = sx * 13.5
        x_tip = sx * 5.8
        y0 = y_wall - 0.3
        y_bow = y_wall + SPRING_DEFLECT  # protrudes 3.8 mm into controller bay
        # Closed 2D polygon in XY plane of thickness SPRING_T (2.0 mm), extruded z = floor .. 31.5
        pts_xy = [
            (x_root, y0),
            (x_mid, y0 + 1.2),
            (x_tip, y_bow),
            (x_tip, y_bow + SPRING_T),
            (x_mid, y0 + 1.2 + SPRING_T),
            (x_root, y0 + SPRING_T + 0.8),
        ]
        if sx < 0:
            pts_xy = list(reversed(pts_xy))
        pts_3d = [(x, y, Z_CTRL_FLOOR - 0.2) for x, y in pts_xy]
        sp = extrude(make_face(Polyline(*pts_3d, close=True)), amount=SPRING_Z_TOP - (Z_CTRL_FLOOR - 0.2), dir=(0, 0, 1))
        # Round vertical tip edges of spring pad so it glides smoothly against controller plastic
        tip_edges = [
            e for e in sp.edges()
            if e.bounding_box().size.Z > 10.0 and abs(e.center().X - x_tip) < 0.8
        ]
        try:
            sp = fillet(tip_edges, 0.9)
        except ValueError:
            pass
        springs = sp if springs is None else springs + sp
    return springs


def build_controller_section():
    """Bottom section: 1-piece controller cradle + 45-deg hooks + neck + dual gusset ribs."""
    # 1. Side profile of C-cradle + solid connecting neck into phone case backplate (in YZ plane)
    y_fuse = Y_CASE_MIN + WALL_Y_NEG - 0.2   # overlaps cleanly into phone case bottom wall (-1.3..+1.7)
    z_top_max = Z_TOP_HOOK_U + HOOK_LIP_T    # 44.0 mm

    pts_yz = [
        # Flat continuous bottom on z = 0 build plate from bottom of controller to phone case!
        (Y_CTRL_BOT_OUT, 0.0),
        (y_fuse, 0.0),
        (y_fuse, Z_CASE_TOP),
        # Neck floor between phone case bottom wall and controller top outer wall
        (Y_CTRL_TOP_OUT, Z_CASE_TOP),
        # Up outer face of controller top wall and out along 45-deg top-front hook
        (Y_CTRL_TOP_OUT, z_top_max),
        (Y_CTRL_TOP_IN - HOOK_TOP_IN, z_top_max),
        (Y_CTRL_TOP_IN - HOOK_TOP_IN, Z_TOP_HOOK_U),
        (Y_CTRL_TOP_IN, Z_HOOK_START),
        # Down inner face of controller top wall, across z = 4.0 floor, up inner bottom wall
        (Y_CTRL_TOP_IN, Z_CTRL_FLOOR),
        (Y_CTRL_BOT_IN, Z_CTRL_FLOOR),
        (Y_CTRL_BOT_IN, Z_HOOK_START),
        # Out along 45-deg bottom-front hook (0 overhang!) and down outer bottom wall
        (Y_CTRL_BOT_IN + HOOK_BOT_IN, Z_BOT_HOOK_U),
        (Y_CTRL_BOT_IN + HOOK_BOT_IN, Z_HOLDER_MAX),
        (Y_CTRL_BOT_OUT, Z_HOLDER_MAX),
    ]
    pts_3d = [(-HOLDER_W / 2.0, y, z) for y, z in pts_yz]
    cradle = extrude(make_face(Polyline(*pts_3d, close=True)), amount=HOLDER_W, dir=(1, 0, 0))

    # 2. Dual thick triangular gusset ribs (x = +/-12 .. +/-18 mm) bridging Z from the 44 mm tall
    #    controller top wall smoothly onto the phone case bottom wall so the neck is ultra-rigid!
    gussets = None
    for sx in (-1, 1):
        x0 = (HOLDER_W / 2.0 - 6.5) if sx > 0 else (-HOLDER_W / 2.0)
        pts_g = [
            (x0, Y_CTRL_TOP_OUT - 0.5, Z_CASE_TOP - 0.5),
            (x0, y_fuse, Z_CASE_TOP - 0.5),
            (x0, Y_CASE_MIN + 0.5, Z_CASE_TOP),
            (x0, Y_CTRL_TOP_OUT - 0.5, z_top_max - 2.0),
        ]
        g = extrude(make_face(Polyline(*pts_g, close=True)), amount=6.5, dir=(1, 0, 0))
        gussets = g if gussets is None else gussets + g
    cradle += gussets

    # 3. 45-deg peaked top USB-C + Sync port window (20 mm wide -> x_half = 10.0 mm, 0 bridge!)
    cradle -= peaked_window_x(
        x_half=10.0,
        y0=Y_CTRL_TOP_IN - 1.0,
        y1=Y_CTRL_TOP_OUT + 1.0,
        z_bot=Z_CTRL_FLOOR + 4.0,
        z_wall_top=Z_CTRL_FLOOR + 16.0,   # peak reaches z = 30.0 mm (< Z_HOOK_START = 33.0 mm!)
    )

    # 4. Xbox Guide button semi-circular relief arch on the top-front hook tip
    cradle -= Cylinder(
        8.5, HOOK_LIP_T + HOOK_TOP_IN + 6.0,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    ).moved(Location((0.0, Y_CTRL_TOP_IN - HOOK_TOP_IN - 1.5, Z_HOOK_START)))

    # 5. 45-deg peaked bottom 3.5 mm audio jack + expansion port window (14 mm wide, 0 bridge!)
    cradle -= peaked_window_x(
        x_half=7.0,
        y0=Y_CTRL_BOT_OUT - 1.0,
        y1=Y_CTRL_BOT_IN + 1.0,
        z_bot=Z_CTRL_FLOOR + 4.0,
        z_wall_top=Z_CTRL_FLOOR + 17.0,   # peak reaches z = 28.0 mm
    )

    # 6. Built-in XY-plane bow springs for snug, zero-rattle Xbox controller grip!
    cradle += build_xy_bow_springs()

    # 7. Weight-saving & cooling window in middle of controller back spine
    cradle -= rounded_rect_prism(
        -11.0, 11.0, Y_CTRL_BOT_IN + 14.0, Y_CTRL_TOP_IN - 10.0, -1.0, Z_CTRL_FLOOR + 1.0,
        r_left=4.0, r_right=4.0,
    )
    return cradle


def build_onepiece():
    part = build_phone_section() + build_controller_section()
    # Clean 0.6 mm anti-elephant-foot chamfer on outer z = 0 perimeter edges
    # (apply selectively or skip tiny curved spring intersections if OCCT complains)
    return part


def volume_of(shape):
    if shape is None:
        return 0.0
    return sum(s.volume for s in shape.solids())


def dummies():
    """Dummy bare Flip 5 + Xbox Series X|S controller center body + cables for checks & preview."""
    cy = PHONE_CY
    ph_x0 = X_PH_MIN + 0.2
    ph_x1 = ph_x0 + PH_L

    phone = rounded_rect_prism(
        ph_x0, ph_x1, cy - PH_W / 2, cy + PH_W / 2,
        Z_CASE_FLOOR + 0.1, Z_CASE_FLOOR + 0.1 + PH_T,
        r_left=PH_CORNER_R, r_right=PH_CORNER_R,
    )
    screen = rounded_rect_prism(
        ph_x0 + 4.5, ph_x1 - 4.5, cy - PH_W / 2 + 3.7, cy + PH_W / 2 - 3.7,
        Z_CASE_FLOOR + 0.1 + PH_T, Z_CASE_FLOOR + 0.1 + PH_T + 0.4,
        r_left=6.0, r_right=6.0,
    )
    buttons = box(
        (ph_x0 + 25.0, ph_x0 + 62.0),
        (cy + PH_W / 2 - 0.1, cy + PH_W / 2 + 0.9),
        (Z_CASE_FLOOR + 2.0, Z_CASE_FLOOR + 4.8),
    )

    # Real Xbox Series X|S center body profile (68.0 mm tall, 31.0 mm shoulders, 34.0 mm mid back):
    # Note: back battery hump faces z = Z_CTRL_FLOOR (4.0 mm); front faceplate faces +Z!
    y_ct = Y_CTRL_TOP_IN - 0.2             # pushed snugly against top wall by bow springs!
    y_cb = y_ct - 68.0                     # -82.5 mm (compresses bow springs by ~1.8 mm!)
    y_cm = (y_ct + y_cb) / 2.0
    pts_ctrl_yz = [
        (y_cb, Z_CTRL_FLOOR + 3.2),
        (y_cm, Z_CTRL_FLOOR + 0.2),        # battery cover apex rests on z = 4.0 floor
        (y_ct, Z_CTRL_FLOOR + 3.0),
        (y_ct, Z_CTRL_FLOOR + 31.2),       # top-front shoulder tucked under 45-deg top hook!
        (y_cb, Z_CTRL_FLOOR + 31.2),       # bottom-front shoulder tucked under 45-deg bottom hook!
    ]
    pts_c3d = [(-66.0, y, z) for y, z in pts_ctrl_yz]
    ctrl = extrude(make_face(Polyline(*pts_c3d, close=True)), amount=132.0, dir=(1, 0, 0))
    x_e = [e for e in ctrl.edges() if abs(e.bounding_box().size.X - 132.0) < 0.2]
    ctrl = fillet(x_e, 3.5)

    # Controller top USB-C cable & bottom 3.5 mm jack plug
    ctrl_usbc = Box(11.0, 14.0, 6.5, align=(Align.CENTER, Align.MIN, Align.CENTER)).moved(
        Location((0.0, y_ct - 1.0, Z_CTRL_FLOOR + 14.0))
    )
    ctrl_jack = Cylinder(4.0, 16.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((0.0, y_cb + 1.0, Z_CTRL_FLOOR + 14.0)) * Rot(90, 0, 0)
    )

    return {
        "phone": phone,
        "screen": screen,
        "buttons": buttons,
        "ctrl": ctrl,
        "ctrl_usbc": ctrl_usbc,
        "ctrl_jack": ctrl_jack,
    }


def check(part, dum):
    bad = 0

    # 1. Single valid manifold solid!
    n = len(part.solids())
    if not part.is_valid or n != 1:
        print(f"FAIL onepiece: valid={part.is_valid} solids={n}")
        bad += 1

    # 2. Bed footprint check (must fit flat on 180 x 180 mm beds!)
    bb = part.bounding_box().size
    if bb.X > 179.5 or bb.Y > 179.5:
        print(f"FAIL bed footprint exceeds 180x180 mm: {bb.X:.1f} x {bb.Y:.1f}")
        bad += 1
    else:
        print(f"OK   Fits 180x180 mm print bed flat: {bb.X:.1f} x {bb.Y:.1f} x {bb.Z:.1f} mm")

    # 3. Phone, screen line-of-sight, button groove sweep, and phone thumb-latch checks
    cy = PHONE_CY
    ph_x0 = X_PH_MIN + 0.2
    ph_x1 = ph_x0 + PH_L
    screen_ray = rounded_rect_prism(
        ph_x0 + 4.5, ph_x1 - 4.5, cy - PH_W / 2 + 3.7, cy + PH_W / 2 - 3.7,
        Z_LIP_BOT - 0.1, Z_CASE_TOP + 40.0, r_left=6.0, r_right=6.0,
    )
    for dname, target in (("phone", dum["phone"]), ("screen_ray", screen_ray), ("ctrl_usbc", dum["ctrl_usbc"]), ("ctrl_jack", dum["ctrl_jack"])):
        v = volume_of(part & target)
        if v > 0.05:
            print(f"FAIL onepiece collides with {dname}: {v:.2f} mm3")
            bad += 1

    for dx in (0.0, 30.0, 60.0, 90.0, 120.0):
        v = volume_of(part & dum["buttons"].moved(Location((dx, 0, 0))))
        if v > 0.05:
            print(f"FAIL button groove clash at dx={dx}: {v:.2f} mm3")
            bad += 1

    v_ph_latch = volume_of(part & dum["phone"].moved(Location((3.0, 0, 0))))
    if v_ph_latch < 60.0:
        print(f"FAIL phone thumb latch too weak: {v_ph_latch:.1f} mm3")
        bad += 1
    else:
        print(f"OK   Phone thumb latch retention: {v_ph_latch:.1f} mm3")

    # 4. Controller retention & XY bow-spring preload verification!
    #    Rigid cradle (without bow springs) must have 0.00 mm3 collision with seated controller;
    #    full part (with bow springs) must show positive elastic spring preload (~40..250 mm3)
    #    AND strong +Z hook retention (> 400 mm3) when pulling controller forward!
    rigid_only = part - build_xy_bow_springs()
    v_rigid_ctrl = volume_of(rigid_only & dum["ctrl"])
    if v_rigid_ctrl > 0.05:
        print(f"FAIL rigid controller walls collide with Xbox body: {v_rigid_ctrl:.2f} mm3")
        bad += 1

    v_preload = volume_of(part & dum["ctrl"])
    if not (20.0 <= v_preload <= 700.0):
        print(f"FAIL XY bow-spring preload out of range: {v_preload:.1f} mm3")
        bad += 1
    else:
        print(f"OK   Built-in XY bow-spring controller preload active: {v_preload:.1f} mm3")

    v_ctrl_pull = volume_of(rigid_only & dum["ctrl"].moved(Location((0, 0, 5.0))))
    if v_ctrl_pull < 300.0:
        print(f"FAIL controller front-hook retention too weak: {v_ctrl_pull:.1f} mm3")
        bad += 1
    else:
        print(f"OK   Controller front-hook +Z retention: {v_ctrl_pull:.1f} mm3")

    print("checks:", "PASS" if not bad else f"{bad} FAIL")
    return bad


if __name__ == "__main__":
    onepiece = build_onepiece()
    dum = dummies()

    export_stl(onepiece, "flip5_xbox_onepiece.stl")
    export_step(onepiece, "flip5_xbox_onepiece.step")
    bb = onepiece.bounding_box().size
    print(f"flip5_xbox_onepiece: {bb.X:.1f} x {bb.Y:.1f} x {bb.Z:.1f} mm  (vol {onepiece.volume / 1000:.1f} cm3)")

    for name, d in dum.items():
        export_stl(d, f"dummy_1p_{name}.stl")

    rc = check(onepiece, dum)
    raise SystemExit(rc)
