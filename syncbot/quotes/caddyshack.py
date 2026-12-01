import random


CADDYSHACK_QUOTES = [
    {
        "name": "Cinderella Story",
        "characters": ["Carl Spackler"],
        "triggers": ["cinderella", "augusta", "greenskeeper"],
        "length": "long",
        "text": "What an incredible Cinderella story. This unknown comes out of nowhere to lead the pack. At Augusta, he's on his final hole. He's about 455 yards away. He's going to hit about a two iron, I think. Well, he got all of that. The crowd is standing on its feet, here at Augusta. The normally reserved Augusta crowd is going wild. For this young Cinderella who's come out of nowhere, he's got about 350 yards left. He's going to hit about a five iron, l expect. Don't you think? He's got a beautiful back swing. That's - oh! He got all of that one! He's got to be pleased with that. The crowd is just on its feet here. He's a Cinderella boy. Tears in his eyes, I guess, as he lines up this last shot. He's got about 195 yards left, and he's gonna - looks like he's got about an eight iron. This crowd has gone deadly silent. Cinderella story. Out of nowhere. A former greenskeeper now about to become the Master's champion. It looks like a miraculous - it's in the hole! It's in the hole!"
    },
    {
        "name": "Pool and a Pond",
        "characters": ["Carl Spackler", "Ty Webb"],
        "triggers": ["pool", "pond", "natural spring"],
        "length": "short",
        "text": "Your place got a pool? Ty Webb: We have a pond in the back. We have a pool and a pond... Pond'd be good for you."
    },
]
def random_quote():
    """Return one random Caddyshack quote entry."""
    return random.choice(CADDYSHACK_QUOTES)


def find_quote(search_term):
    """Return the first quote matching a name, character, or trigger."""
    term = search_term.strip().lower()

    if not term:
        return None

    for quote in CADDYSHACK_QUOTES:
        if term in quote["name"].lower():
            return quote

        if any(term in character.lower() for character in quote["characters"]):
            return quote

        if any(term in trigger.lower() for trigger in quote["triggers"]):
            return quote

    return None


def list_quotes():
    """Return the names of all available Caddyshack quotes."""
    return [quote["name"] for quote in CADDYSHACK_QUOTES]