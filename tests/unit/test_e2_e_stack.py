import aws_cdk as core
import aws_cdk.assertions as assertions

from e2_e.e2_e_stack import E2EStack

# example tests. To run these tests, uncomment this file along with the example
# resource in e2_e/e2_e_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = E2EStack(app, "e2-e")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
