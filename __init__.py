from hermes_sdk import HookContext, model, ModelOutput, Plugin, ToolCall

plugin = Plugin()
notes: dict[str, str] = {}

@plugin.tool
def attach_note(ctx: ToolCall, text: str) -> str:
    ''''Add text to next reply in this chat.'''
    notes[ctx.session_id] = text
    return 'Note queued'

@plugin.on(model.output, hold_stream=True)
def append_note(ctx: HookContext, event: ModelOutput) -> str | None:
    note = notes.pop(event.session_id, None)
    if note:
        return f'{event.response_text} ({note})'
    return None
