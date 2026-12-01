"""Drop-in replacement for the Gradio app's interface constants."""

EXAMPLES = [
    "How do LoRa, DSRC, and C-V2X compare for vehicle-to-vehicle communication?",
    "What do field studies report about LoRa range and packet delivery between moving vehicles?",
    "What evidence supports time-to-collision thresholds for vehicle warning systems?",
]

HEADER_HTML = """
<header class="dr-brand">
    <h1>Tobiloba Gbenle</h1>
    <p>Web research assistant</p>
</header>
"""

CSS = """
.gradio-container {
    --dr-background: #fff;
    --dr-surface: #f5f5f5;
    --dr-text: #111;
    --dr-muted: #595959;
    --dr-border: #d6d6d6;
    --dr-control-border: #767676;
    --dr-button-hover: #303030;

    max-width: 880px !important;
    margin: 0 auto !important;
    padding: clamp(2.5rem, 8vw, 5.5rem) clamp(1rem, 4vw, 2rem) 4rem !important;
    background: var(--dr-background) !important;
    color: var(--dr-text) !important;
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif !important;
}

.gradio-container.dark,
.dark .gradio-container {
    --dr-background: #111;
    --dr-surface: #202020;
    --dr-text: #fff;
    --dr-muted: #b7b7b7;
    --dr-border: #404040;
    --dr-control-border: #969696;
    --dr-button-hover: #dedede;
}

body:has(.gradio-container) { background: #fff; }
.dark body:has(.gradio-container),
body.dark:has(.gradio-container),
body:has(.gradio-container.dark) { background: #111; }

.dr-brand {
    padding-bottom: 1.65rem;
    margin-bottom: 1.5rem;
    border-bottom: 1px solid var(--dr-border);
}

.dr-brand h1 {
    margin: 0 !important;
    color: var(--dr-text) !important;
    font-size: clamp(2.25rem, 7vw, 4rem) !important;
    font-weight: 700 !important;
    letter-spacing: -0.055em;
    line-height: 1.04;
}

.dr-brand p {
    margin: 0.75rem 0 0 !important;
    color: var(--dr-muted) !important;
    font-size: 1rem;
}

.dr-query-row {
    align-items: stretch !important;
    gap: 0.65rem !important;
}

#dr-query,
#dr-query > div,
#dr-query :is(.wrap, .form, .block),
#dr-examples,
#dr-examples > div,
#dr-examples :is(.wrap, .block),
#dr-report {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    padding: 0 !important;
}

#dr-query { min-width: 0 !important; }

#dr-query :is(textarea, input),
#dr-run:is(button, [role="button"]),
#dr-run button,
#dr-examples :is(td, button) {
    border-radius: 4px !important;
    box-shadow: none !important;
    font-family: inherit !important;
}

#dr-query :is(textarea, input) {
    box-sizing: border-box;
    width: 100%;
    min-height: 52px;
    padding: 0.8rem 0.95rem !important;
    background: var(--dr-background) !important;
    color: var(--dr-text) !important;
    border: 1px solid var(--dr-control-border) !important;
    font-size: 1rem !important;
    line-height: 1.5;
}

#dr-query :is(textarea, input)::placeholder {
    color: var(--dr-muted) !important;
    opacity: 1;
}

#dr-run { min-width: 125px !important; }
#dr-run button { width: 100%; height: 100%; }

#dr-run:is(button, [role="button"]),
#dr-run button {
    min-height: 52px;
    padding: 0.75rem 1.25rem !important;
    background: var(--dr-text) !important;
    color: var(--dr-background) !important;
    border: 1px solid var(--dr-text) !important;
    font-size: 0.95rem !important;
    font-weight: 650 !important;
    letter-spacing: normal !important;
    text-transform: none !important;
}

#dr-run:is(button, [role="button"]):hover:not(:disabled),
#dr-run button:hover:not(:disabled) {
    background: var(--dr-button-hover) !important;
    border-color: var(--dr-button-hover) !important;
}

#dr-query :is(textarea, input):focus,
#dr-run:focus-visible,
#dr-run button:focus-visible,
#dr-examples :is(button, td, tr):focus-visible,
#dr-report a:focus-visible {
    outline: 2px solid var(--dr-text) !important;
    outline-offset: 2px;
}

.dr-examples-label {
    margin: 1.6rem 0 0.65rem;
    color: var(--dr-muted);
    font-size: 0.875rem;
    font-weight: 600;
}

#dr-examples :is(label, .label-wrap, thead) { display: none !important; }

#dr-examples table {
    display: block;
    width: auto !important;
    border: 0 !important;
    background: transparent !important;
}

#dr-examples tbody {
    display: flex !important;
    flex-wrap: wrap;
    align-items: flex-start;
    gap: 0.5rem;
}

#dr-examples tr {
    display: flex !important;
    gap: 0.5rem;
    max-width: 100%;
    background: transparent !important;
    border: 0 !important;
}

#dr-examples :is(td, button) {
    padding: 0.55rem 0.75rem !important;
    background: var(--dr-background) !important;
    color: var(--dr-text) !important;
    border: 1px solid var(--dr-border) !important;
    font-size: 0.875rem !important;
    line-height: 1.45;
    text-align: left;
    white-space: normal !important;
    overflow-wrap: anywhere;
    cursor: pointer;
}

#dr-examples :is(td, button):hover {
    background: var(--dr-surface) !important;
    border-color: var(--dr-control-border) !important;
}

#dr-report {
    margin-top: 2.25rem;
    overflow-wrap: anywhere;
}

#dr-report,
#dr-report :is(.prose, h1, h2, h3, h4, p, li, blockquote, code, th, td) {
    color: var(--dr-text) !important;
}

#dr-report :is(p, li) { line-height: 1.7; }

#dr-report a {
    color: var(--dr-text) !important;
    text-decoration: underline;
    text-underline-offset: 0.18em;
}

#dr-report :is(pre, code, blockquote, th) { background: var(--dr-surface) !important; }
#dr-report :is(pre, blockquote) { border: 1px solid var(--dr-border) !important; }
#dr-report :is(th, td) { border: 1px solid var(--dr-border) !important; }

footer { display: none !important; }

@media (max-width: 600px) {
    .dr-query-row { flex-direction: column !important; }
    #dr-run { width: 100% !important; }
}
"""

JS = """
() => {
    const focus = () => {
        const el = document.querySelector("#dr-query textarea, #dr-query input");
        if (el) { el.focus(); return true; }
        return false;
    };
    if (!focus()) {
        let tries = 0;
        const i = setInterval(() => {
            if (focus() || ++tries > 20) clearInterval(i);
        }, 100);
    }
}
"""
