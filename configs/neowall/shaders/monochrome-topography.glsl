// Cupertino Obsidian — Monochrome Topographic Contours (NeoWall / Shadertoy GLSL)
float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    vec2 u = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(hash(i + vec2(0.0, 0.0)), hash(i + vec2(1.0, 0.0)), u.x),
        mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x),
        u.y
    );
}

void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 p = (fragCoord - 0.5 * iResolution.xy) / min(iResolution.x, iResolution.y);
    float t = iTime * 0.08;

    float n = noise(p * 2.2 + vec2(t, -t * 0.6)) * 0.65
            + noise(p * 4.5 - vec2(t * 0.5, t)) * 0.35;

    float lines = abs(fract(n * 9.0) - 0.5);
    float contour = 1.0 - smoothstep(0.0, 0.045, lines);

    vec3 base = vec3(0.035, 0.038, 0.045);
    vec3 lineCol = vec3(0.24, 0.25, 0.28);
    vec3 col = mix(base, lineCol, contour * 0.55);

    fragColor = vec4(col, 1.0);
}
