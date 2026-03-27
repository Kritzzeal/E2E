from aws_cdk import (
    # Duration,
    Stack,
    aws_dynamodb as dynamodb,
    aws_lambda as _lambda,
    RemovalPolicy
    # aws_sqs as sqs,
)
from constructs import Construct

class E2EStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # The code that defines your stack goes here
        # 1. DynamoDB Table
        table = dynamodb.Table(
            self, "MyTable",
            partition_key=dynamodb.Attribute(
                name="id",
                type=dynamodb.AttributeType.STRING
            ),
            removal_policy=RemovalPolicy.DESTROY # Only for practice/dev
        )

        # 2. Lambda Function
        lambda_function = _lambda.Function(
            self, "MyFunc",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="handler.handler",
            code=_lambda.Code.from_asset("lambda"),
            environment={
                "TABLE_NAME": table.table_name,
            },
        )

# ISSUE TO FIX: The Lambda has the env var, but no IAM permission to read/write.
# TASK: Uncomment the line below or use table.grant_read_write_data(lambda_function)
        table.grant_read_write_data(lambda_function)