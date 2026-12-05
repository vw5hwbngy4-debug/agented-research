# Meshes, plants, blending, lights and a static sky contribution

Discovery ID: scene-loads  
Revision: R138 laboratory  
Initiative: Codex  
Evidence class: native-measured  
Origin date: not securely dated

Visible bench and tree groups and twenty active dynamic lights increased native tick times in the fixture. The tested glass group and small sky show no separate significant cost in this comparison. The first mesh trial failed to load actors and was retained as rejected.

## Scope and limits

Native tick time approximates frame time. No exact GPU timing or additive city-wide cost is available.

## Technical dependency

See the finding and its linked evidence for engine use, authored geometry and what was separately verified.

## Evidence references

- Runs/LitD3D9/Metrics.json — preserved, hash 01be41c97ff1ab3c161205bdbd3247ed7046edfeb95dcb0f06895b3bf38ebf35
- Runs/LitOpenGL/Metrics.json — preserved, hash 7d9ba3b0803165ca9a26c03e8ec18356bb75a624cae214deeb5f5c382de0bca6
- Runs/SmokeBench/Metrics.json — preserved, hash 17117dc432d98e914bb94580b2ea61a12dba6dd42c151efa20ff409f458b0093

Demonstration section: 03:10 · measurement-chart

## Related

- material-switches
- runtime-performance

## Asset references

