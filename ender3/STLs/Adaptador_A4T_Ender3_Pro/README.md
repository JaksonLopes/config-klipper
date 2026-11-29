# Adaptador A4T — Ender 3 Pro (Switchwire)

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

## Carro_VRoller_A4T_v22_porca_quadrada.stl
Mesma placa v22 com os **dois insertos M3 da frente trocados por porca quadrada** (2026-11-29).
O inserto ficava baixo demais e o M3x20 não sobrava para fora da face de cima, onde a A4T desliza.

- **Meias-luas removidas**: a frente ficou reta (y 53,54), só com as aberturas das porcas.
- Bolso do inserto (Ø4,6 × 6 mm) preenchido; furo Ø3,4 da face de cima (z 18,95) até z 5,8 (cego).
- Cavidade para porca **M3 DIN 562 (5,5 × 1,8 mm)**: **5,7 mm** de largura (0,1 mm por lado; não gira,
  a diagonal da porca é 7,8 mm) e 2,2 mm de altura,
  entre z 8,25 e **10,45 (faceada com o topo das antigas meias-luas)**, aberta pela frente.
- Com **M3x20 (cabeça de 3 mm)**: a rosca atravessa a porca e sobra 1,8 mm abaixo dela; a cabeça fica
  **4,5 mm acima** da face de cima. Furos em X 36,74 e 67,74, Y 50,44 (31 mm entre eles).
- Script: `reconstrucao/porca.py` (vão, parafuso e medidas da porca são parâmetros no topo).
- **Rebaixos Ø10,5 × 2 mm** para arruela M5 (Ø10) + porca nos três eixos das roldanas, no lado de cima
  (degrau em z 6,95 → fundo em z 4,95): frente-esq (24,74; 46,67), frente-dir (79,74; 46,67) e
  trás/excêntrico (52,24; 6,47). Dão 2 mm a mais de rosca para os parafusos das roldanas.
- Porca quadrada conferida: 5,5 mm de lado (informado pelo dono). Não impressa ainda.

## Espacador_BLTouch_{0,5 | 1,0 | 1,5 | 2,0}mm.stl
Calços para regular a altura do BLTouch no carro (2026-11-29), com o **contorno arredondado da aba
do BLTouch** do carro v22 (medido no corte da aba e espelhado para ficar simétrico):

- **27,2 × 12,4 mm**: orelhas R4,6 em volta dos furos M3, topo e base retos a 6,2 mm do eixo dos
  furos, transição inclinada como na aba, cantos R1.
- Dois furos **Ø3,4** (M3) a **18 mm** de distância (padrão do BLTouch) e furo central **Ø7,5**
  (mesmo do `Calcos_BLTouch` original).
- Espessuras 0,5 / 1,0 / 1,5 / 2,0 mm. Script: `reconstrucao/espacador.py` (parâmetros no topo).
- Para o de 0,5 mm sair na medida, use camada inicial de 0,25 (ou camadas de 0,1); com camada
  inicial 0,2 + 0,25 o fatiador entrega 0,45 mm.
