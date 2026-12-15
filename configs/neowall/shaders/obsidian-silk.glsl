// Cupertino Obsidian — Monochrome Liquid Silk Shader (NeoWall / Shadertoy GLSL)
void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 uv = fragCoord / iResolution.xy;
    vec2 p = (fragCoord - 0.5 * iResolution.xy) / min(iResolution.x, iResolution.y);
    float t = iTime * 0.18;

    float w1 = sin(p.x * 2.4 + t + sin(p.y * 1.8 - t * 0.7));
    float w2 = cos(p.y * 2.8 - t * 0.8 + sin(p.x * 2.1 + t * 0.5));
    float silk = smoothstep(-0.9, 0.9, (w1 + w2) * 0.5);

    float sheen = pow(max(0.0, 1.0 - abs(w1 - w2)), 3.0) * 0.08;
    float lum = mix(0.035, 0.13, silk) + sheen;

    // Subtle vignette for depth
    float vig = 1.0 - smoothstep(0.4, 1.35, length(p));
    lum *= mix(0.65, 1.0, vig);

    fragColor = vec4(vec3(lum), 1.0);
}
