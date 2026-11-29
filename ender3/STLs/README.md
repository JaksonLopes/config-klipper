# Peças 3D da Ender 3 (Switchwire / A4T)

## Carro_VRoller_A4T_v22.stl
Placa do carro com roldanas V para a cabeça A4T (com braço do suporte do BLTouch).
**STL reconstruído do G-code** (o STL original foi perdido): Anycubic Slicer Next, Kobra X,
PETG, camada 0,25 mm, gerado em 2026-10-22 (`..._A4T_v22_plate(02)_PETG_0.25_1h27m14s.gcode`).

- 86,2 × 55,4 × 22,7 mm, ~53,8 cm³ sólidos; malha estanque.
- Método: contornos de parede externa de cada camada (regra par-ímpar para furos),
  +0,21 mm de meia largura de linha, camada 0 trocada pela 1 (pata de elefante do fatiador),
  prismas unidos e malha reparada. Scripts em `reconstrucao/` (nesta pasta) (`parse.py` → `recon.py` → `mesh.py`).
- Precisão de décimos de milímetro. **Não comparado com o STL original e não impresso em ABS.**
- Para ABS: encolhimento ~0,5–0,7% (escalar ~100,6% se o encaixe for justo); mesa quente, brim, câmara fechada.
