"""Cross-bank quality gates for all deterministic interview content."""

from app.controllers.hr_controller import _HR_QUESTION_BANK
from app.controllers.technical_controller import CURATED_QUESTION_BANK
from app.data.aptitude_questions import QUESTIONS as APTITUDE_QUESTIONS
from app.data.company_questions import COMPANIES, QUESTIONS as COMPANY_QUESTIONS


def _assert_unique_nonempty(values: list[str]) -> None:
    assert all(value.strip() for value in values)
    assert len(values) == len(set(values))


def test_combined_question_bank_has_release_scale_and_unique_ids():
    all_questions = (
        list(APTITUDE_QUESTIONS)
        + list(COMPANY_QUESTIONS)
        + list(_HR_QUESTION_BANK)
        + list(CURATED_QUESTION_BANK)
    )

    assert len(all_questions) >= 175
    _assert_unique_nonempty([question.id for question in all_questions])


def test_technical_bank_has_balanced_domain_coverage_and_review_material():
    domains = {question.domain for question in CURATED_QUESTION_BANK}
    assert domains == {
        "Algorithms",
        "Coding",
        "DBMS",
        "Data Structures",
        "OOP",
        "Operating Systems",
        "Programming",
        "Software Engineering",
    }
    for domain in domains:
        assert len([q for q in CURATED_QUESTION_BANK if q.domain == domain]) >= 5
    _assert_unique_nonempty([question.question for question in CURATED_QUESTION_BANK])
    assert all(question.expected_concepts for question in CURATED_QUESTION_BANK)
    assert all(question.ideal_answer.strip() for question in CURATED_QUESTION_BANK)


def test_hr_bank_is_unique_and_covers_real_interview_competencies():
    _assert_unique_nonempty([question.question for question in _HR_QUESTION_BANK])
    assert len({question.category for question in _HR_QUESTION_BANK}) == len(_HR_QUESTION_BANK)
    assert {"Leadership", "Integrity and judgment", "Conflict handling"}.issubset(
        {question.category for question in _HR_QUESTION_BANK}
    )


def test_company_bank_has_traceable_sources_and_category_variety():
    company_ids = {company.id for company in COMPANIES}
    assert {question.company_id for question in COMPANY_QUESTIONS} == company_ids
    for company_id in company_ids:
        questions = [q for q in COMPANY_QUESTIONS if q.company_id == company_id]
        assert len(questions) >= 4
        assert len({q.category for q in questions}) >= 2
    assert all(question.source_title.strip() for question in COMPANY_QUESTIONS)
    assert all(question.source_url.startswith("https://") for question in COMPANY_QUESTIONS)
    assert all(
        question.source_kind in {"candidate_report", "frequently_asked_collection"}
        for question in COMPANY_QUESTIONS
    )
    assert all(question.focus_points and question.answer_outline.strip() for question in COMPANY_QUESTIONS)
