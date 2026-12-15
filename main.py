from fastapi import FastAPI, Depends
from security import verify_api_key, check_rate_limit
from schemas import AnswerRequest, AnswerResponse, StructuredRequest, StructuredResponse,AnswerRequestV2
from service import answer_question


app = FastAPI(title='Concept API')

@app.get("/health")
def health():
    return {'status': 'ok'}

@app.post("/v1/answer", response_model=AnswerResponse)
def answer(body: AnswerRequest):
    return answer_question(
        question=body.question,
        context=body.context
    )
@app.post("/v1/answer-brief", response_model=AnswerResponse)
def answer_brief(body: AnswerRequest):
    return answer_question(
        question=body.question,
        context=body.context,
        instuctions='Give brief answer.'
    )

@app.post("/v1/answer-structured", response_model=StructuredResponse)
def answer_structured(body: StructuredRequest):
    if body.format == 'bullets':
        instructions = 'Return answer as bullet points.'
    else:
        instructions = 'Return answer as a question-and-answer list.'
    result= answer_question(
        question=body.question,
        context=body.context,
        instuctions=instructions
    )
    result['format'] = body.format
    return result

@app.post("/v2/answer", 
          response_model=AnswerResponse)
def answer_v2(body: AnswerRequestV2,
              api_key: str = Depends(verify_api_key)):
    client_id = api_key

    check_rate_limit(client_id)
    return answer_question(
        question=body.question,
        context=body.context
    )