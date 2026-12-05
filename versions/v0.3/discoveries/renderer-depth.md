# Depth, order and BSP as separate rendering questions

Discovery ID: renderer-depth  
Revision: R138 laboratory  
Initiative: Codex  
Evidence class: native-measured  
Origin date: not securely dated

Matched specimens varied gap, camera distance, renderer, D3D9 near range and CSG. Reversing brush insertion order changed the winning colour without reproducing the Paris striping. The measured buffers were D3D9 24-bit and OpenGL 16-bit.

## Scope and limits

Different renderer paths are confounded. The order result is a fixture finding, not a threshold for Paris.

## Technical dependency

Existing native D3D9 and OpenGL devices tested with original controlled geometry.

## Evidence references

- Analyse/Diepte-pixels.csv — preserved, hash 17529a961c6d63a3ca82a5b631b6a595e1c8e92e5230f5bc35b8967af035839c
- Analyse/D3D9-projectiebron.txt — preserved, hash a90e3b5f296777edaa6b8f2c891975d6a572ff0ab6f504b04d6ed2015d6a2abe

Demonstration section: 02:57 · native-montage

## Related

- paving-artifact
- bsp-piers

## Asset references

