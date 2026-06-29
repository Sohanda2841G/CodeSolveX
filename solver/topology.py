# topology.py

TOPOLOGY = {

    "Up": {
        "face": "Up",
        "adjacent": ["Front", "Right", "Back", "Left"]
    },

    "Down": {
        "face": "Down",
        "adjacent": ["Front", "Left", "Back", "Right"]
    },

    "Right": {
        "face": "Right",
        "adjacent": ["Up", "Front", "Down", "Back"]
    },

    "Left": {
        "face": "Left",
        "adjacent": ["Up", "Back", "Down", "Front"]
    },

    "Front": {
        "face": "Front",
        "adjacent": ["Up", "Right", "Down", "Left"]
    },

    "Back": {
        "face": "Back",
        "adjacent": ["Up", "Left", "Down", "Right"]
    }

}