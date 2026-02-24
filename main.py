import asyncio

from generated.evaluators.componentize_py_types import Ok
from generated.evaluators import evaluation_metrics
from generated.evaluators.evaluation_metrics.imports import client
from generated.evaluators.evaluation_metrics.imports.wasi_http_types import (
    Fields,
    Method_Get,
    Request,
    Scheme_Http,
)


class EvaluationMetrics(evaluation_metrics.EvaluationMetrics):
    def accuracy(self, input: evaluation_metrics.EvaluationInput) -> float:
        return 1


async def main() -> None:
    headers = Fields.from_list([("accept", b"*/*")])
    _, trailers = evaluation_metrics.result_option_wasi_http_types_fields_wasi_http_types_error_code_future(
        lambda: Ok(None)
    )
    request, _request_done = Request.new(headers, None, trailers, None)
    request.set_method(Method_Get())
    request.set_scheme(Scheme_Http())
    request.set_authority("google.com")

    response = await client.send(request)
    print(response)

    evaluators = EvaluationMetrics()
    metric = evaluators.accuracy(
        evaluation_metrics.EvaluationInput(
            input="question",
            output="answer",
            expected_output=None,
        )
    )
    print(metric)


if __name__ == "__main__":
    asyncio.run(main())
