
from app.audit import write_audit_event


def invoke_model(system_prompt, user_prompt, user_id='local_user', metadata=None):
    write_audit_event(
        'model_invocation_request',
        {
            'user_id': user_id,
            'provider': 'simulated',
            'system_prompt': system_prompt,
            'user_prompt': user_prompt,
            'metadata': metadata or {},
        },
    )
    response = 'Simulated model response: request processed through the AI security lab control plane.'
    write_audit_event(
        'model_invocation_response',
        {
            'user_id': user_id,
            'provider': 'simulated',
            'response': response,
            'metadata': metadata or {},
        },
    )
    return {'provider': 'simulated', 'response': response}
