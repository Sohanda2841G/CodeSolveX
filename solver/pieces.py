# pieces.py

edges = {

    # ---------- WHITE ----------
    "WG": [
        ("White", (2,1)),
        ("Green", (0,1))
    ],

    "WR": [
        ("White", (1,2)),
        ("Red", (0,1))
    ],

    "WB": [
        ("White", (0,1)),
        ("Blue", (0,1))
    ],

    "WO": [
        ("White", (1,0)),
        ("Orange", (0,1))
    ],

    # ---------- MIDDLE LAYER ----------

    "GR": [
        ("Green", (1,2)),
        ("Red", (1,0))
    ],

    "RB": [
        ("Red", (1,2)),
        ("Blue", (1,0))
    ],

    "BO": [
        ("Blue", (1,2)),
        ("Orange", (1,0))
    ],

    "OG": [
        ("Orange", (1,2)),
        ("Green", (1,0))
    ],

    # ---------- YELLOW ----------

    "YG": [
        ("Yellow", (0,1)),
        ("Green", (2,1))
    ],

    "YR": [
        ("Yellow", (1,2)),
        ("Red", (2,1))
    ],

    "YB": [
        ("Yellow", (2,1)),
        ("Blue", (2,1))
    ],

    "YO": [
        ("Yellow", (1,0)),
        ("Orange", (2,1))
    ]

}

# pieces.py

corners = {

    # ---------- WHITE LAYER ----------

    "WGO": [
        ("White",  (2,0)),
        ("Green",  (0,0)),
        ("Orange", (0,2))
    ],

    "WGR": [
        ("White",  (2,2)),
        ("Green",  (0,2)),
        ("Red",    (0,0))
    ],

    "WBR": [
        ("White",  (0,2)),
        ("Blue",   (0,0)),
        ("Red",    (0,2))
    ],

    "WBO": [
        ("White",  (0,0)),
        ("Blue",   (0,2)),
        ("Orange", (0,0))
    ],

    # ---------- YELLOW LAYER ----------

    "YGO": [
        ("Yellow", (0,0)),
        ("Green",  (2,0)),
        ("Orange", (2,2))
    ],

    "YGR": [
        ("Yellow", (0,2)),
        ("Green",  (2,2)),
        ("Red",    (2,0))
    ],

    "YBR": [
        ("Yellow", (2,2)),
        ("Blue",   (2,0)),
        ("Red",    (2,2))
    ],

    "YBO": [
        ("Yellow", (2,0)),
        ("Blue",   (2,2)),
        ("Orange", (2,0))
    ]

}