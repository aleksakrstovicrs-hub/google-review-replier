from triage import is_urgent
from checks import has_signature


def test_two_stars_is_urgent():
    assert is_urgent({"rating": 2}) == True


def test_five_stars_is_not_urgent():
    assert is_urgent({"rating": 5}) == False


def test_reply_with_signature_passes():
    reply = "Hvala vam puno!\nTim galerije ArtMoment"
    assert has_signature(reply) == True