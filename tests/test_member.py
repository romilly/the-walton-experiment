import pytest

from the_walton_experiment.member import Member
from the_walton_experiment.library import Library


def test_member_has_name():
    member = Member(name="Alice")

    assert member.name == "Alice"


class TestMemberManagement:
    def test_library_starts_with_no_members(self):
        library = Library()

        assert library.member_count() == 0

    def test_add_member_to_library(self):
        library = Library()
        member = Member(name="Alice")

        library.add_member(member)

        assert library.member_count() == 1

    def test_member_can_only_be_added_once(self):
        library = Library()
        member = Member(name="Alice")
        library.add_member(member)

        with pytest.raises(ValueError, match="already a member"):
            library.add_member(member)

    def test_find_member_by_name(self):
        library = Library()
        member = Member(name="Alice")
        library.add_member(member)

        found = library.find_member_by_name("Alice")

        assert found == member

    def test_find_member_returns_none_when_not_found(self):
        library = Library()

        found = library.find_member_by_name("Bob")

        assert found is None

    def test_remove_member(self):
        library = Library()
        member = Member(name="Alice")
        library.add_member(member)

        library.remove_member(member)

        assert library.member_count() == 0

    def test_remove_non_member_raises_error(self):
        library = Library()
        member = Member(name="Alice")

        with pytest.raises(ValueError, match="not a member"):
            library.remove_member(member)

    def test_member_count_equals_added_minus_removed(self):
        library = Library()
        alice = Member(name="Alice")
        bob = Member(name="Bob")
        charlie = Member(name="Charlie")

        library.add_member(alice)
        library.add_member(bob)
        library.add_member(charlie)
        library.remove_member(bob)

        assert library.member_count() == 2
