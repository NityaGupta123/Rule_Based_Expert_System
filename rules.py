rules = [

    {
        "if": ["fever", "cough"],
        "then": "flu"
    },

    {
        "if": ["flu"],
        "then": "rest_needed"
    },

    {
        "if": ["fever", "rash"],
        "then": "measles"
    },

    {
        "if": ["headache", "fever"],
        "then": "viral_infection"
    },

    {
        "if": ["viral_infection"],
        "then": "doctor_consultation"
    }
]