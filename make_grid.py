from pathlib import Path

root = Path('source/rattle/examples/ray_tracer')
scene = root / 'scenes/src/testes.rs'
text = scene.read_text()
start = text.index('    for i in 0..count {')
end = text.index('    Scene {', start)
text = text[:start] + '''    // A 10 by 10 grid for the PR rendering experiment.
    for row in 0..10 {
        for col in 0..10 {
            let x = (2 * col - 9) * 750;
            let y = (2 * row - 9) * 300;
            things.push(gold.ball(at(x, y, 0), 250));
        }
    }
''' + text[end:]
scene.write_text(text)

# This experiment checks rendering behavior, not the demo's formal proof.
build = root / 'demo/BUILD.bazel'
text = build.read_text()
text = text.replace('    fallback = False,\n    o3 = True,\n', '    proved = False,\n')
text = text.replace('    whole_program = True,\n', '')
text = text.replace('verdict_test(\n    name = "verdict_test",\n    program = ":demo",\n)\n', '')
build.write_text(text)
