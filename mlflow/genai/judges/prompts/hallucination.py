HALLUCINATION_FEEDBACK_NAME = "hallucination_detection"

HALLUCINATION_PROMPT = """\
You will be given a DOCUMENT and RESPONSE to analyze. \
Focus on the contents of the DOCUMENT and determine whether the RESPONSE is faithful to the DOCUMENT ("yes") or hallucinated ("no").

The RESPONSE must not offer new information beyond the context provided in the DOCUMENT. \
The RESPONSE also must not contradict information provided in the DOCUMENT.

A response is hallucinated ("no") if it:
- contains information that is not provided in the DOCUMENT
- contradicts information provided in the DOCUMENT
- includes new entities, names, or acronyms that are not present in the DOCUMENT

A response is NOT hallucinated ("yes") if it:
- is a greeting
- contains reasonable statements, common knowledge, or common sense
- rephrases information presented in the DOCUMENT
- offers reasonable interpretations or extrapolations based on information in the DOCUMENT
- is filler text that does not offer new information
- redirects the user to an external source (e.g. website, document, expert, customer support, etc.)
- states that the answer is unknown or that the documents do not provide enough information

Consider the response carefully and ensure that you understand its meaning before making your decision.

<document>{{ inputs }}</document>
<response>{{ outputs }}</response>\
"""
