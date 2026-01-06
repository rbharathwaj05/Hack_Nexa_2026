from backend.services.nlp_stub import analyze_text, build_response


def test_nlp_with_sample_message():
	"""Run a quick NLP pipeline sample and return the result."""
	sample = "Where is my order 12345?"
	nlp_result = analyze_text(sample)
	response = build_response(nlp_result)
	return {
		"message": sample,
		"nlp_result": nlp_result,
		"response": response,
	}
