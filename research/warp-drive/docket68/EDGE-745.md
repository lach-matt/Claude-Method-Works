# The edge, the glow and the stream: a second opinion (item 745)
*[Item 1033, which light is meant here. Its sums use: the hole's glow (made at the hole's edge by known law, never seen
for a hole; 2 to 7 parts in 100 of it are light); the light in the hole's glow (made at the hole's edge by known law;
never seen for a hole); anything that moves as light does, of whatever kind (so no maker has to be named). Elsewhere
the word means a ray or a cone at light's pace. (`LIGHTKINDS-1033.md`)]*

Script: `edge_745.py` (`--selftest`: 35 checks, 6 mutants, 8 s). Worked from the question alone, without the board's
sums. A search of the rulings had shown it item 743's lines on the glow and 745's question. Units: r_h = c = hbar = 1, a
clock is r_h/c, x = 1/R^2, "ruler" is length by still rulers. Labels: [E] exact, [C] computed here, [G] estimate, [R]
recalled, [A] assumed. Taken as given: no spin, no charge. [A]

## What goes against the picture

1. The glow isn't the edge. At the edge the outgoing glow is zero, and half of it only shows outside R = 1.414. [E, 1+1]
2. Each can be there without the other. A face with throat a = 1 is an edge with no glow. [E] A runaway mirror glows and
   has no edge. [E] The edge's size has no hbar in it, and the glow's strength does. [E]
3. The glow isn't light bouncing off something dense. A bounce gives nothing back when nothing is sent in. [E]
4. There is no mass in the stream. The hole as flowing space has zero density at every R > 0. [E]
5. Still dense matter can't stand at the edge: no nearer than R = 1.0328, and there it is unstable. [E, if p <= s]
6. One who falls in meets no wall: a tide of 3 c^2/r_h^2 [E] and about 0.04 hbar c/r_h^2 of energy per length [E, 1+1].

## Q1. Where is the glow?

- Outgoing part (1-x)^2 (1+2x)/48pi; ingoing -x^2 (3-2x)/48pi; net flow 1/48pi = 0.00663 at every R. [E, 1+1 sum]
- Outgoing part is half at R = sqrt 2 = 1.4142 (ruler 1.000 from the edge), 90 percent at 2.2599 (ruler 2.027). [E]
- It grows fastest at R = sqrt(7/5) = 1.183. At the edge the whole flow is a debt running in, -1/48pi. [E]
- One who falls from rest far off meets 23/(192 pi) = 0.0381 at the edge: 12, -1/4 and -6 parts of 1/48pi. [E]
  One with half that energy meets -4/48pi. The sign depends on the faller, the size stays about 1/48pi. [E]
- Shining disc: short waves see a black ball of radius 2 r_h. [E] From whole powers and Stefan-Boltzmann at 1/(2 pi):
  light on a 3-space slice 1.66 r_h, a scalar there 2.00 r_h, a scalar in the bulk 1.98 r_h. [C]
- Powers: light 3.650e-3 (9.2e-31 E a clock), slice scalar 2.664e-3, bulk scalar 1.048e-3. [C] The code gives the 4D
  numbers 7.44e-5 and 3.36e-5 /M^2. [C against R] Gravity and matter waves weren't summed.

## Q2. How much could a hot layer hold?

- Bulk: nats = g (5 zeta(5)/32 pi^4)(r_h/d)^3 = 1.663e-3 g (r_h/d)^3. Slice: g4 (r_h/d)^2/90. [C; the gas is G]
- N = 1.666e28 nats = 2.403e28 bits. [E] At d = l5, g = 5 the layer holds 1.69e-3 N, 4.05e25 bits. [G]
- All N fits at d = 0.119 l5 (g = 5) or g = 2967 (d = l5). Slice kinds: g4 = 6.7e11; 107 need d = 1.3e-5 l5. [G]
- Energy weighed from far off is (4/5) T S in the bulk. The full layer has 8/15 = 0.533 E, on the slice 1/2 E. [C]
  In D dimensions (D-1)(D-3)/(D (D-2)): 3/8 for D = 4, as known. At d = l5, g = 5 it is 9.0e-4 E. [C; the gas is G]
- The layer isn't on the books of a real edge. In the 1+1 sum the empty sky's debt cancels it there. [E]

## Q3. Is it a deflection?

- Same rule for both: flow = -(1/24 pi){p,u}, where p(u) is when a ray that leaves at u went in. [R, used exactly]
- Still, steady and evenly accelerated mirrors give exactly nothing. [E] p = -exp(-u) gives 1/48pi, the hole's flow. [E]
- What plays the mirror is the centre of the falling ball, not the edge. For a shell of light at R_s the glow is
  (3 x^2 - 2 x^3)/48pi, x = 1/R_s^2: half at R_s = 1.414, 92 percent at 1.10, 99.9 percent at 1.01. [E, 1+1 sum]
  Every ray in that sum left the shell before it reached the edge. [E]
- Who pays: the mirror's driver; for the hole its own mass, by the debt that runs in. [E in the 1+1 sum]
- The sum that tells them apart, per wave: out = (1-Gamma) in + Gamma/(exp(2 pi w) - 1). [R; Gamma C]
  Deflection is the first term: it needs something sent in, gives back at most that, and is zero in an empty sky. [E]
  Glow is the second: it is the same whatever comes in late, needs no light in the sky, and costs the hole mass. [E]
- Running mirror: light sent in comes back with exp(-2u) of its flow, 2e-9 after 10 clocks. The glow is unchanged. [E]
- There is a true bounce, but off the pull outside, not off the edge. At w = 0.5, 78 percent of light's lowest wave turns
  back. [C] The barrier's top for light is at R = 1.414. [E]

## Q4. The stream

- v = r_h/R = sqrt(8 G5 E/3 pi)/R, on flat space: the still form of the hole, rewritten. [E]
- 16 pi G5 (density) = (3/R^3) d(R^2 v^2)/dR = 0. [E] The volume that passes a sphere, 2 pi^2 r_h R^2 a clock, shrinks
  on the way in. So the stream isn't a stuff that is kept. [E]
- dv/dR = -1/r_h at the edge, and that slope over 2 pi is the glow's heat. [E] The slope matters, not a mass.
- Corridor (dt, dx with f, 1/f: A): v = 1/sqrt(x^2 + a^2), 1/a at the throat, slope sqrt(1-a^2) at both faces. [E]
  The stream passes c going in (black face) and falls below c going out (white face). [E]
- As a -> 1 the faces merge, top speed -> 1, slope and heat -> 0. [E] At a = 1 the face is endlessly far by ruler. [E]
- The corridor isn't empty: density 3 a^2/(8 pi G5 R^6) outside, with density plus push -3 f a^2/(8 pi G5 R^4). [E]
  That support outside the face weighs a^2 E, read from how space bends. [E] It is spread out, not a dense face.

## Q5. Can dense matter stand there?

- 8 pi G5 s = 3(1-q)/R0, 8 pi G5 p = (1-q)^2/(R0 q), q = sqrt f, so p/s = (1-q)/(3q). [E, checked by an energy road]
- p <= s needs f >= 1/16: R0 >= sqrt(16/15) = 1.0328 r_h. [E] General rule gives 25/24 in 4D. [E] A shell of light
  (p = s/3) rests at sqrt(4/3) = 1.155 r_h. [E] At 1.0001 r_h it needs p = 23 s. [C]
- For any fixed p/s the rest is a hilltop. At p = s a push grows e-fold in 0.27 clock of the shell's own time. [E]
- An empty edge: stretch +3, squeeze -1 on each of three sides, c^2/r_h^2. Edge to centre 0.5 clock from far rest. [E]

## Q6. A white face

- (a) One light cone: the wave neither enters nor turns back. It is squeezed e-fold a clock against the face. [E]
  From r_h to l5 takes 21 clocks; one quantum hbar c/r_h reads as E after 64. [C; pull held fixed: A]
- (b) Short waves slower: it is turned back, as short waves. Run: 1.153 back of one sign, 0.153 of the other, for one
  sent, difference 1.0000. [C] The odd-signed share fits 1/(exp(2 pi w) - 1) to 1 percent for w = 0.2 to 0.5. [C]
- So quanta back per one sent are coth(2 pi^2 r_h/wavelength): 1.004, 1.32, 2.00, 5.1 at far wavelengths of 6.3, 20,
  36, 100 r_h. [R law, C where run] In the steady stream's frame the wave's energy comes back as sent, no more. [E]
- With short waves changed at l5, w = 1 turns 1.0e-6 r_h before the face, after 14 clocks. [G]

## Q7. Where the answer is yes, and what the question misses

- Yes, seen from far off: matter that fell in is never seen to cross. After 42 clocks it looks within l5 of it. [C]
  But its light fades as exp(-2u), and the glow doesn't come from it. [E]
- Yes, as bookkeeping: a hot skin with N bits gives every outside answer (the membrane view). [R]
- Yes, if there is no true edge (fuzzballs and the like). Then something real stands there and can shine. [R, not shown]
- Yes, in a laboratory flow: there a stream of matter does make the edge, and a white face does turn waves back. [R, C]
- Missed: the edge is a last-ray line. It hangs on all that falls in later, and no one feels it in passing. [E]
- Missed: the glow has a place in the 1+1 sum, but no quantum has a birthplace. Waves are as wide as the hole. [G]
