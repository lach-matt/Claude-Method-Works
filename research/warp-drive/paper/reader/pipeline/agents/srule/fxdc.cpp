// fxdc.cpp: S-RULE pilot of an exactly specified mixed-precision defect correction for the corner cell.
//   outer step: r := B + I(G) - G in fx<6> (B = 320); sigma with 2^-sigma <= max|r| < 2^(1-sigma);
//   inner: d~ := floor_{B'}(2^sigma r); NI times d~ := r~ + I'(tangent of Psi at G, applied to d~) in fx<LL> (B' = 64(LL-1)),
//          the tangent by forward differentiation of the same sequence of definitions (t := a.b -> t' := a'.b + a.b');
//   update: G := G + floor_B(2^-sigma d~).
// usage: fxdc config NO NI [ref]
#define BSOLV_NO_MAIN
#include "solver.cpp"
#include "fx.h"
#ifndef LL
#define LL 2
#endif
typedef fx<6> F; typedef fx<LL> FL;
static F toF(const Real& a) { return from_double<6>(a.hi) + from_double<6>(a.l1) + from_double<6>(a.l2) + from_double<6>(a.l3); }
static FL lowof(const F& x) { FL r; for (int i = 0; i < LL; i++) r.w[i] = x.w[6 - LL + i]; return r; }   // floor to B'
static F shl(const F& x, int s) { // exact x 2^s, 0 <= s
  F r = x; while (s >= 64) { for (int i = 5; i > 0; i--) r.w[i] = r.w[i - 1]; r.w[0] = 0; s -= 64; }
  if (s) { for (int i = 5; i > 0; i--) r.w[i] = (r.w[i] << s) | (r.w[i - 1] >> (64 - s)); r.w[0] <<= s; } return r; }
static F sar(const F& x, int s) { // floor(x / 2^s), 0 <= s
  F r = x; uint64_t ext = r.neg() ? ~0ULL : 0;
  while (s >= 64) { for (int i = 0; i < 5; i++) r.w[i] = r.w[i + 1]; r.w[5] = ext; s -= 64; }
  if (s) { for (int i = 0; i < 5; i++) r.w[i] = (r.w[i] >> s) | (r.w[i + 1] << (64 - s)); r.w[5] = (uint64_t)((int64_t)r.w[5] >> s); } return r; }
static F highof(const FL& d, int sigma) { // floor_B(2^-sigma d), d in 2^-B' Z
  F r; uint64_t ext = d.neg() ? ~0ULL : 0; for (int i = 0; i < 6; i++) r.w[i] = ext;
  for (int i = 0; i < LL; i++) r.w[6 - LL + i] = d.w[i];     // the value d itself in fx<6>
  return sar(r, sigma);
}
static double now() { return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
template<class T> struct Dual { T v, d; };
template<class T> inline Dual<T> operator*(const Dual<T>& a, const Dual<T>& b) { return {a.v * b.v, a.d * b.v + a.v * b.d}; }
template<class T> inline Dual<T> operator*(const Dual<T>& a, const T& c) { return {a.v * c, a.d * c}; }
template<class T> inline Dual<T> operator*(const T& c, const Dual<T>& a) { return {c * a.v, c * a.d}; }
template<class T> inline Dual<T> operator+(const Dual<T>& a, const Dual<T>& b) { return {a.v + b.v, a.d + b.d}; }
template<class T> inline Dual<T> operator-(const Dual<T>& a, const Dual<T>& b) { return {a.v - b.v, a.d - b.d}; }
template<class T> inline Dual<T> operator-(const Dual<T>& a) { return {-a.v, -a.d}; }

template<int L> struct CellC {   // the cell's constants in fx<L>
  int nA, nB; size_t NN;
  std::vector<fx<L>> Bf, E3, E4, iE3, iE2, XF, KF, Dv, Dx, D1, D2, W4, V4, Qx, du, idu, R, iRs, Ru, Rv, Wv, OM2, iOM2;
  fx<L> ihv, ihx, hx, hv; bool first = true; std::vector<fx<L>> Qv, QQ, iE4;
};
template<int L> static void derivs_jets(const CellC<L>& c, const std::vector<fx<L>>& G, std::vector<fx<L>>* Dq) {
  // Dq: per field arrays D, Du, Dv, Dx, Dxx, Dvx (6 x NF x NN) from G
  const int nA = c.nA, nB = c.nB; const size_t NN = c.NN;
  std::vector<fx<L>> Gv(NF * NN), Gxi(3 * NN), Gx(NF * NN), Gxx(4 * NN), Gvx(NF * NN);
  for (int f = 0; f < NF; f++) for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
    acc<L> s; for (int bb = 0; bb < nB; bb++) s.add(c.Dv[b * nB + bb], G[f * NN + IX(a, bb, k, nB)]);
    Gv[f * NN + IX(a, b, k, nB)] = s.get() * c.ihv;
    if (f < 3) { acc<L> s2; for (int aa = 0; aa < nA; aa++) s2.add(c.Dx[a * nA + aa], G[f * NN + IX(aa, b, k, nB)]); Gxi[f * NN + IX(a, b, k, nB)] = s2.get() * c.ihx; }
  }
  auto xap = [&](const std::vector<fx<L>>& Dm, const fx<L>* in, fx<L>* out, int rows) {
    for (int r = 0; r < rows; r++) for (int k = 0; k < NX; k++) { acc<L> s; for (int l = 0; l < NX; l++) s.add(Dm[(size_t)k * NX + l], in[(size_t)r * NX + l]); out[(size_t)r * NX + k] = s.get(); } };
  xap(c.D1, G.data(), Gx.data(), NF * nA * nB); xap(c.D2, G.data(), Gxx.data(), 4 * nA * nB); xap(c.D1, Gv.data(), Gvx.data(), NF * nA * nB);
  for (int q = 0; q < 6; q++) Dq[q].assign(NF * NN, fx<L>(0));
  for (size_t idx = 0; idx < NN; idx++) { size_t ab = idx / NX; int b = ab % nB;
    for (int f = 0; f < NF; f++) { size_t i = f * NN + idx;
      Dq[0][i] = c.E4[b] * G[i]; Dq[3][i] = c.E4[b] * Gx[i];
      Dq[2][i] = muli(c.E3[b] * G[i], 4) + c.E4[b] * Gv[i];
      Dq[5][i] = muli(c.E3[b] * Gx[i], 4) + c.E4[b] * Gvx[i];
      Dq[4][i] = f < 4 ? c.E4[b] * Gxx[i] : fx<L>(0);
      Dq[1][i] = f < 3 ? (c.E4[b] * Gxi[i]) * c.idu[ab] : fx<L>(0); } }
}
template<int L> static void integrate_first(const CellC<L>& c, const std::vector<fx<L>>& Psi, const std::vector<fx<L>>& Phi, std::vector<fx<L>>& out) {
  const int nA = c.nA, nB = c.nB; const size_t NN = c.NN; std::vector<fx<L>> t1(NN); out.assign(NF * NN, fx<L>(0));
  for (int f = 0; f < 4; f++) {
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
      acc<L> s; for (int bb = 0; bb < nB; bb++) s.add(c.W4[b * nB + bb], Psi[f * NN + IX(a, bb, k, nB)] * c.iE3[bb]); t1[IX(a, b, k, nB)] = s.get(); }
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
      acc<L> s; for (int aa = 0; aa < nA; aa++) s.add(c.Qx[a * nA + aa], t1[IX(aa, b, k, nB)]); out[f * NN + IX(a, b, k, nB)] = c.hx * s.get(); }
  }
  for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
    acc<L> s; for (int bb = 0; bb < nB; bb++) s.add(c.V4[b * nB + bb], Phi[IX(a, bb, k, nB)] * c.iE2[bb]); out[FS * NN + IX(a, b, k, nB)] = s.get(); }
}
template<int L> static void integrate_rest(const CellC<L>& c, const std::vector<fx<L>>& Psi, const std::vector<fx<L>>& Phi, std::vector<fx<L>>& out) {
  const int nA = c.nA, nB = c.nB; const size_t NN = c.NN; std::vector<fx<L>> t1(NN); out.assign(NF * NN, fx<L>(0));
  fx<L> fac = c.hx * c.hv, fac2 = c.hv * c.hv;
  for (int f = 0; f < 4; f++) {
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
      acc<L> s; for (int bb = 0; bb < nB; bb++) s.add(c.Qv[b * nB + bb], Psi[f * NN + IX(a, bb, k, nB)]); t1[IX(a, b, k, nB)] = s.get(); }
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
      acc<L> s; for (int aa = 0; aa < nA; aa++) s.add(c.Qx[a * nA + aa], t1[IX(aa, b, k, nB)]);
      out[f * NN + IX(a, b, k, nB)] = (fac * s.get()) * c.iE4[b]; }
  }
  for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
    acc<L> s; for (int bb = 0; bb < nB; bb++) s.add(c.QQ[b * nB + bb], Phi[IX(a, bb, k, nB)]);
    out[FS * NN + IX(a, b, k, nB)] = (fac2 * s.get()) * c.iE4[b]; }
}
template<int L> static void integrate_cell(const CellC<L>& c, const std::vector<fx<L>>& Psi, const std::vector<fx<L>>& Phi, std::vector<fx<L>>& out) {
  if (c.first) integrate_first(c, Psi, Phi, out); else integrate_rest(c, Psi, Phi, out);
}
// full jets at a node from the D-quantities (high or low precision), the reference for the tangent
template<int L> static void jets_full(const CellC<L>& c, size_t ab, int k, const fx<L>* D, const fx<L>* Du, const fx<L>* Dv, const fx<L>* Dx, const fx<L>* Dxx, const fx<L>* Dvx, fx<L>* J) {
  const fx<L>& x = c.XF[k];
  fx<L> R = c.R[ab] + D[FR]; J[jR] = R; J[jiR] = recip(R);
  fx<L> S = divi(D[FM] + x * D[FM] + D[FN] - x * D[FN], 3);
  J[jES] = fexp<L, 45>(S); J[jiES] = fexp<L, 45>(-S);
  J[jOM2] = c.OM2[ab] * fexp<L, 45>(muli(D[FW], 2)); J[jiOM2] = c.iOM2[ab] * fexp<L, 45>(muli(D[FW], -2));
  J[jRu] = c.Ru[ab] + Du[FR]; J[jRv] = c.Rv[ab] + Dv[FR]; J[jRx] = Dx[FR]; J[jRxx] = Dxx[FR]; J[jRvx] = Dvx[FR];
  J[jWv] = c.Wv[ab] + Dv[FW]; J[jWx] = Dx[FW]; J[jWxx] = Dxx[FW]; J[jWvx] = Dvx[FW];
  for (int q = 0; q < 2; q++) { int f = q ? FN : FM; int o = q ? jn_ : jm_;
    J[o] = D[f]; J[o + 1] = Du[f]; J[o + 2] = Dv[f]; J[o + 3] = Dx[f]; J[o + 4] = Dxx[f]; J[o + 5] = Dvx[f]; }
  J[js_] = D[FS]; J[jsv] = Dv[FS]; J[jsx] = Dx[FS]; J[jsvx] = Dvx[FS];
}


#ifdef INNER_DOUBLE
struct CellD { int nA, nB; size_t NN; bool first; std::vector<double> E3, E4, iE3, iE2, iE4, XF, KF, Dv, Dx, D1, D2, W4, V4, Qx, Qv, QQ, du, idu; double ihv, ihx, hx, hv; };
static void derivs_d(const CellD& c, const std::vector<double>& G, std::vector<double>* Dq) {
  const int nA = c.nA, nB = c.nB; const size_t NN = c.NN;
  std::vector<double> Gv(NF * NN), Gxi(3 * NN), Gx(NF * NN), Gxx(4 * NN), Gvx(NF * NN);
  for (int f = 0; f < NF; f++) for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
    double s = 0; for (int bb = 0; bb < nB; bb++) s += c.Dv[b * nB + bb] * G[f * NN + IX(a, bb, k, nB)];
    Gv[f * NN + IX(a, b, k, nB)] = s * c.ihv;
    if (f < 3) { double s2 = 0; for (int aa = 0; aa < nA; aa++) s2 += c.Dx[a * nA + aa] * G[f * NN + IX(aa, b, k, nB)]; Gxi[f * NN + IX(a, b, k, nB)] = s2 * c.ihx; } }
  auto xap = [&](const std::vector<double>& Dm, const double* in, double* out, int rows) {
    for (int r = 0; r < rows; r++) for (int k = 0; k < NX; k++) { double s = 0; for (int l = 0; l < NX; l++) s += Dm[(size_t)k * NX + l] * in[(size_t)r * NX + l]; out[(size_t)r * NX + k] = s; } };
  xap(c.D1, G.data(), Gx.data(), NF * nA * nB); xap(c.D2, G.data(), Gxx.data(), 4 * nA * nB); xap(c.D1, Gv.data(), Gvx.data(), NF * nA * nB);
  for (int q = 0; q < 6; q++) Dq[q].assign(NF * NN, 0.0);
  for (size_t idx = 0; idx < NN; idx++) { size_t ab = idx / NX; int b = ab % nB;
    for (int f = 0; f < NF; f++) { size_t i = f * NN + idx;
      Dq[0][i] = c.E4[b] * G[i]; Dq[3][i] = c.E4[b] * Gx[i]; Dq[2][i] = 4 * (c.E3[b] * G[i]) + c.E4[b] * Gv[i];
      Dq[5][i] = 4 * (c.E3[b] * Gx[i]) + c.E4[b] * Gvx[i]; Dq[4][i] = f < 4 ? c.E4[b] * Gxx[i] : 0.0; Dq[1][i] = f < 3 ? (c.E4[b] * Gxi[i]) * c.idu[ab] : 0.0; } }
}
static void integrate_d(const CellD& c, const std::vector<double>& Psi, const std::vector<double>& Phi, std::vector<double>& out) {
  const int nA = c.nA, nB = c.nB; const size_t NN = c.NN; std::vector<double> t1(NN); out.assign(NF * NN, 0.0);
  for (int f = 0; f < 4; f++) {
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) { double s = 0;
      if (c.first) for (int bb = 0; bb < nB; bb++) s += c.W4[b * nB + bb] * (Psi[f * NN + IX(a, bb, k, nB)] * c.iE3[bb]);
      else for (int bb = 0; bb < nB; bb++) s += c.Qv[b * nB + bb] * Psi[f * NN + IX(a, bb, k, nB)];
      t1[IX(a, b, k, nB)] = s; }
    for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) { double s = 0;
      for (int aa = 0; aa < nA; aa++) s += c.Qx[a * nA + aa] * t1[IX(aa, b, k, nB)];
      out[f * NN + IX(a, b, k, nB)] = c.first ? c.hx * s : (c.hx * c.hv * s) * c.iE4[b]; } }
  for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) { double s = 0;
    if (c.first) for (int bb = 0; bb < nB; bb++) s += c.V4[b * nB + bb] * (Phi[IX(a, bb, k, nB)] * c.iE2[bb]);
    else for (int bb = 0; bb < nB; bb++) s += c.QQ[b * nB + bb] * Phi[IX(a, bb, k, nB)];
    out[FS * NN + IX(a, b, k, nB)] = c.first ? s : (c.hv * c.hv * s) * c.iE4[b]; }
}
#endif

int main(int argc, char** argv) {
  read_config(argv[1]); int NO = atoi(argv[2]), NI = atoi(argv[3]); int doref = argc > 4 ? atoi(argv[4]) : 0;
  omp_set_num_threads(1); load_consts(CF.consts);
  A_CH = Real(1.0) / Real(500.0); XI_N1 = asinh(Real(-9.0) / A_CH); V_N0 = Real(0.5);
  std::string X = "X" + std::to_string(CF.M); const Mat& xn = C_(X + "_x"); NX = CF.M + 1; XN.assign(xn.a.begin(), xn.a.end());
  D1x = &C_(X + "_D1"); D2x = &C_(X + "_D2");
  for (auto& q : D1x->a) D1d.push_back(lead2(q)); for (auto& q : D2x->a) D2d.push_back(lead2(q));
  for (int i = 0; i < jEND; i++) JI[i] = jidx(JN[i]);
  for (int i = 0; i < RHS_NK; i++) KC.push_back(Real((double)RHS_KNUM[i]) / Real((double)RHS_KDEN[i]));
  for (int i = 0; i < RHS_NK; i++) { KClo.push_back(LowReal((double)RHS_KNUM[i]) / LowReal((double)RHS_KDEN[i])); KCd.push_back((double)RHS_KNUM[i] / (double)RHS_KDEN[i]); }
  for (auto& q : D1x->a) D1lo.push_back(cvt<LowReal>(q)); for (auto& q : D2x->a) D2lo.push_back(cvt<LowReal>(q));
  CF.floor = 1e-300; CF.tol = 1e-300;
  std::vector<Real> xb = breaks(XI_N1, CF.xi_hi, CF.ncol[0], CF.xib[0]), vb = breaks(V_N0, CF.v_hi, CF.nrow[0], CF.vbk[0]);
  int row = argc > 5 ? atoi(argv[5]) : 0;
  Geom g0 = make_geom(XI_N1, XI_N1 + Real(1e-3), vb[0], vb[1], true);
  Edge left; std::vector<Real> tG0, tR0; { std::vector<Real> bG, bRv; n1_row(g0, bG, bRv, vb[0], left, tG0, tR0); }
  Geom g = make_geom(xb[0], xb[1], vb[0], vb[1], true);
  Edge bottom; Real vbot = V_N0;
  if (row == 1) {   // cell (0, 0) by the solver in quad-double gives the lower edge of cell (0, 1)
    std::vector<Real> G00, sv00; CellOut c0 = solve_cell(g, left, nullptr, V_N0, G00, sv00);
    fprintf(stderr, "cell (0,0) by qd: last %.2e\n", c0.last);
    const size_t N0 = (size_t)g.nA * g.nB * NX;
    bottom.G.assign((size_t)NF * g.nA * NX, Real(0.0));
    for (int f = 0; f < NF; f++) for (int a = 0; a < g.nA; a++) for (int k = 0; k < NX; k++)
      bottom.G[((size_t)f * g.nA + a) * NX + k] = G00[f * N0 + IX(a, g.nB - 1, k, g.nB)];
    bottom.sv = sv00; vbot = vb[1];
    Geom g1n = make_geom(XI_N1, XI_N1 + Real(1e-3), vb[1], vb[2], false);
    Edge left1; std::vector<Real> tG1, tR1; n1_row(g1n, tG0, tR0, vb[1], left1, tG1, tR1); left = left1;
    g = make_geom(xb[0], xb[1], vb[1], vb[2], false);
  }
  CellC<6> H; H.nA = g.nA; H.nB = g.nB; H.NN = (size_t)g.nA * g.nB * NX; const size_t NN = H.NN; const int nA = H.nA, nB = H.nB;
  H.first = (row == 0);
  std::vector<Real> Gref, svTop;
  if (doref) { double t0 = now(); CellOut co = solve_cell(g, left, row ? &bottom : nullptr, vbot, Gref, svTop); fprintf(stderr, "qd reference %.1f s, last %.2e\n", now() - t0, co.last); }
  H.Bf.resize(NF * NN);
  { F eb = toF(vbot - V_N0); F eb4 = ((eb * eb) * eb) * eb;
    for (int f = 0; f < NF; f++) for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) for (int k = 0; k < NX; k++) {
      F val(0);
      if (row == 0) { if (f < 4) val = toF(left.G[((size_t)f * nB + b) * NX + k]); }
      else {
        F e = toF(g.v[b] - V_N0); F e4 = ((e * e) * e) * e; F ie4 = recip(e4);
        F Db = eb4 * toF(bottom.G[((size_t)f * nA + a) * NX + k]);
        if (f < 4) { F Dl = e4 * toF(left.G[((size_t)f * nB + b) * NX + k]); F Dc = eb4 * toF(bottom.G[((size_t)f * nA + 0) * NX + k]);
                     val = (Db + Dl - Dc) * ie4; }
        else val = (Db + toF(g.v[b] - vbot) * toF(bottom.sv[(size_t)a * NX + k])) * ie4;
      }
      H.Bf[f * NN + IX(a, b, k, nB)] = val; } }
  size_t NS = (size_t)nA * nB;
  for (auto* v : {&H.R, &H.iRs, &H.Ru, &H.Rv, &H.Wv, &H.OM2, &H.iOM2, &H.du, &H.idu}) v->resize(NS);
  for (int a = 0; a < nA; a++) for (int b = 0; b < nB; b++) { Seed s = seed_at(g.xi[a], g.v[b]); size_t ab = a * nB + b;
    H.R[ab] = toF(s.R); H.Ru[ab] = toF(s.Ru); H.Rv[ab] = toF(s.Rv); H.Wv[ab] = toF(s.Wv); H.OM2[ab] = toF(s.OM2); H.du[ab] = toF(s.dudxi);
    H.iRs[ab] = recip(H.R[ab]); H.iOM2[ab] = recip(H.OM2[ab]); H.idu[ab] = recip(H.du[ab]); }
  H.E3.resize(nB); H.E4.resize(nB); H.iE3.resize(nB); H.iE2.resize(nB);  // row 1: no node at v = 1/2
  for (int b = 0; b < nB; b++) { F ef = toF(g.v[b] - V_N0); H.E3[b] = ef * ef * ef; H.E4[b] = H.E3[b] * ef; H.iE3[b] = recip(H.E3[b]); H.iE2[b] = recip(ef * ef); }
  H.XF.resize(NX); for (int k = 0; k < NX; k++) H.XF[k] = toF(XN[k]);
  H.KF.resize(RHS_NK); for (int i = 0; i < RHS_NK; i++) H.KF[i] = toF(KC[i]);
  auto conv = [&](const Mat& m) { std::vector<F> o(m.a.size()); for (size_t i = 0; i < o.size(); i++) o[i] = toF(m.a[i]); return o; };
  H.Dv = conv(*g.Dv); H.Dx = conv(*g.Dx); H.D1 = conv(*D1x); H.D2 = conv(*D2x); if (row == 0) { H.W4 = conv(*g.W4); H.V4 = conv(*g.V4); } H.Qx = conv(*g.Qx);
  H.ihv = recip(toF(g.hv)); H.ihx = recip(toF(g.hxi)); H.hx = toF(g.hxi); H.hv = toF(g.hv);
  H.iE4.resize(nB); for (int b = 0; b < nB; b++) H.iE4[b] = recip(H.E4[b]);
  H.Qv = conv(*g.Qv); H.QQ.assign((size_t)nB * nB, F(0));
  for (int i = 0; i < nB; i++) for (int j = 0; j < nB; j++) { acc<6> a_; for (int l = 0; l < nB; l++) a_.add(H.Qv[i * nB + l], H.Qv[l * nB + j]); H.QQ[i * nB + j] = a_.get(); }
  // the low-precision constants: each the floor of the high one
  CellC<LL> Lc; Lc.nA = nA; Lc.nB = nB; Lc.NN = NN;
  auto lv = [&](const std::vector<F>& v) { std::vector<FL> o(v.size()); for (size_t i = 0; i < v.size(); i++) o[i] = lowof(v[i]); return o; };
  Lc.E3 = lv(H.E3); Lc.E4 = lv(H.E4); Lc.iE3 = lv(H.iE3); Lc.iE2 = lv(H.iE2); Lc.XF = lv(H.XF); Lc.KF = lv(H.KF);
  Lc.Dv = lv(H.Dv); Lc.Dx = lv(H.Dx); Lc.D1 = lv(H.D1); Lc.D2 = lv(H.D2); Lc.W4 = lv(H.W4); Lc.V4 = lv(H.V4); Lc.Qx = lv(H.Qx);
  Lc.du = lv(H.du); Lc.idu = lv(H.idu); Lc.R = lv(H.R); Lc.Ru = lv(H.Ru); Lc.Rv = lv(H.Rv); Lc.Wv = lv(H.Wv); Lc.OM2 = lv(H.OM2); Lc.iOM2 = lv(H.iOM2);
  Lc.ihv = lowof(H.ihv); Lc.ihx = lowof(H.ihx); Lc.hx = lowof(H.hx); Lc.hv = lowof(H.hv); Lc.first = H.first;
  Lc.Qv = lv(H.Qv); Lc.QQ = lv(H.QQ); Lc.iE4 = lv(H.iE4);
  // Psi at the seed (high)
  std::vector<F> Psi0(5 * NN);
  { F Z[NF]; for (auto& z : Z) z = F(0);
    for (size_t idx = 0; idx < NN; idx++) { int k = idx % NX; size_t ab = idx / NX; F J[jEND], Jp[RHS_NJ], o[5];
      jets_full(H, ab, k, Z, Z, Z, Z, Z, Z, J); for (int i = 0; i < jEND; i++) Jp[JI[i]] = J[i];
      rhs_eval(Jp, H.KF.data(), H.XF[k], o); for (int i = 0; i < 5; i++) Psi0[i * NN + idx] = o[i]; } }
  // the high map: Gn = B + I(G); returns the jets of G rounded to low precision (the reference of the tangent)
  std::vector<FL> Jref((size_t)NN * jEND);
  auto high_map = [&](const std::vector<F>& G, std::vector<F>& Gn) {
    std::vector<F> Dq[6]; derivs_jets(H, G, Dq);
    std::vector<F> Psi(4 * NN), Phi(NN);
    for (size_t idx = 0; idx < NN; idx++) { int k = idx % NX; size_t ab = idx / NX;
      F d[6][NF]; for (int q = 0; q < 6; q++) for (int f = 0; f < NF; f++) d[q][f] = Dq[q][f * NN + idx];
      F J[jEND], Jp[RHS_NJ], o[5]; jets_full(H, ab, k, d[0], d[1], d[2], d[3], d[4], d[5], J);
      for (int i = 0; i < jEND; i++) { Jp[JI[i]] = J[i]; Jref[idx * jEND + i] = lowof(J[i]); }
      rhs_eval(Jp, H.KF.data(), H.XF[k], o);
      Psi[FR * NN + idx] = H.du[ab] * (o[2] - Psi0[2 * NN + idx]); Psi[FM * NN + idx] = H.du[ab] * (o[0] - Psi0[0 * NN + idx]);
      Psi[FN * NN + idx] = H.du[ab] * (o[1] - Psi0[1 * NN + idx]); Psi[FW * NN + idx] = H.du[ab] * (o[3] - Psi0[3 * NN + idx]);
      Phi[idx] = o[4] - Psi0[4 * NN + idx]; }
    std::vector<F> I; integrate_cell(H, Psi, Phi, I);
    Gn.resize(NF * NN); for (size_t i = 0; i < NF * NN; i++) Gn[i] = H.Bf[i] + I[i];
  };
  // the tangent map in low precision: d -> I'(tangent Psi at the reference, applied to d)
  auto tangent_map = [&](const std::vector<FL>& d, std::vector<FL>& out) {
    std::vector<FL> Dq[6]; derivs_jets(Lc, d, Dq);
    std::vector<FL> Psi(4 * NN), Phi(NN);
    typedef Dual<FL> DL;
    for (size_t idx = 0; idx < NN; idx++) { int k = idx % NX; size_t ab = idx / NX; const FL* Jr = &Jref[idx * jEND];
      FL D[NF], Du[NF], Dv[NF], Dx[NF], Dxx[NF], Dvx[NF];
      for (int f = 0; f < NF; f++) { D[f] = Dq[0][f * NN + idx]; Du[f] = Dq[1][f * NN + idx]; Dv[f] = Dq[2][f * NN + idx];
        Dx[f] = Dq[3][f * NN + idx]; Dxx[f] = Dq[4][f * NN + idx]; Dvx[f] = Dq[5][f * NN + idx]; }
      const FL& x = Lc.XF[k];
      FL Jd[jEND];
      Jd[jR] = D[FR]; Jd[jiR] = -((Jr[jiR] * Jr[jiR]) * D[FR]);
      FL Sd = divi(D[FM] + x * D[FM] + D[FN] - x * D[FN], 3);
      Jd[jES] = Jr[jES] * Sd; Jd[jiES] = -(Jr[jiES] * Sd);
      Jd[jOM2] = Jr[jOM2] * muli(D[FW], 2); Jd[jiOM2] = -(Jr[jiOM2] * muli(D[FW], 2));
      Jd[jRu] = Du[FR]; Jd[jRv] = Dv[FR]; Jd[jRx] = Dx[FR]; Jd[jRxx] = Dxx[FR]; Jd[jRvx] = Dvx[FR];
      Jd[jWv] = Dv[FW]; Jd[jWx] = Dx[FW]; Jd[jWxx] = Dxx[FW]; Jd[jWvx] = Dvx[FW];
      for (int q = 0; q < 2; q++) { int f = q ? FN : FM; int o = q ? jn_ : jm_;
        Jd[o] = D[f]; Jd[o + 1] = Du[f]; Jd[o + 2] = Dv[f]; Jd[o + 3] = Dx[f]; Jd[o + 4] = Dxx[f]; Jd[o + 5] = Dvx[f]; }
      Jd[js_] = D[FS]; Jd[jsv] = Dv[FS]; Jd[jsx] = Dx[FS]; Jd[jsvx] = Dvx[FS];
      DL Jp[RHS_NJ], o[5]; for (int i = 0; i < jEND; i++) Jp[JI[i]] = DL{Jr[i], Jd[i]};
      rhs_eval(Jp, Lc.KF.data(), x, o);
      Psi[FR * NN + idx] = Lc.du[ab] * o[2].d; Psi[FM * NN + idx] = Lc.du[ab] * o[0].d; Psi[FN * NN + idx] = Lc.du[ab] * o[1].d;
      Psi[FW * NN + idx] = Lc.du[ab] * o[3].d; Phi[idx] = o[4].d; }
    integrate_cell(Lc, Psi, Phi, out);
  };
#ifdef INNER_DOUBLE
  CellD Dc; Dc.nA = nA; Dc.nB = nB; Dc.NN = NN; Dc.first = H.first;
  auto dv = [&](const std::vector<F>& v) { std::vector<double> o(v.size()); for (size_t i = 0; i < v.size(); i++) o[i] = to_dbl(v[i]); return o; };
  Dc.E3 = dv(H.E3); Dc.E4 = dv(H.E4); Dc.iE3 = dv(H.iE3); Dc.iE2 = dv(H.iE2); Dc.iE4 = dv(H.iE4); Dc.XF = dv(H.XF); Dc.KF = dv(H.KF);
  Dc.Dv = dv(H.Dv); Dc.Dx = dv(H.Dx); Dc.D1 = dv(H.D1); Dc.D2 = dv(H.D2); if (H.first) { Dc.W4 = dv(H.W4); Dc.V4 = dv(H.V4); }
  Dc.Qx = dv(H.Qx); Dc.Qv = dv(H.Qv); Dc.QQ = dv(H.QQ); Dc.du = dv(H.du); Dc.idu = dv(H.idu);
  Dc.ihv = to_dbl(H.ihv); Dc.ihx = to_dbl(H.ihx); Dc.hx = to_dbl(H.hx); Dc.hv = to_dbl(H.hv);
  std::vector<double> Jrd((size_t)NN * jEND);
  auto tangent_d = [&](const std::vector<double>& d, std::vector<double>& out) {
    std::vector<double> Dq[6]; derivs_d(Dc, d, Dq); std::vector<double> Psi(4 * NN), Phi(NN); typedef Dual<double> DD;
    for (size_t idx = 0; idx < NN; idx++) { int k = idx % NX; size_t ab = idx / NX; const double* Jr = &Jrd[idx * jEND];
      double D[NF], Du[NF], Dv[NF], Dx[NF], Dxx[NF], Dvx[NF];
      for (int f = 0; f < NF; f++) { D[f] = Dq[0][f * NN + idx]; Du[f] = Dq[1][f * NN + idx]; Dv[f] = Dq[2][f * NN + idx]; Dx[f] = Dq[3][f * NN + idx]; Dxx[f] = Dq[4][f * NN + idx]; Dvx[f] = Dq[5][f * NN + idx]; }
      double x = Dc.XF[k], Jd[jEND];
      Jd[jR] = D[FR]; Jd[jiR] = -(Jr[jiR] * Jr[jiR] * D[FR]); double Sd = (D[FM] + x * D[FM] + D[FN] - x * D[FN]) / 3;
      Jd[jES] = Jr[jES] * Sd; Jd[jiES] = -(Jr[jiES] * Sd); Jd[jOM2] = Jr[jOM2] * (2 * D[FW]); Jd[jiOM2] = -(Jr[jiOM2] * (2 * D[FW]));
      Jd[jRu] = Du[FR]; Jd[jRv] = Dv[FR]; Jd[jRx] = Dx[FR]; Jd[jRxx] = Dxx[FR]; Jd[jRvx] = Dvx[FR]; Jd[jWv] = Dv[FW]; Jd[jWx] = Dx[FW]; Jd[jWxx] = Dxx[FW]; Jd[jWvx] = Dvx[FW];
      for (int q = 0; q < 2; q++) { int f = q ? FN : FM; int o = q ? jn_ : jm_; Jd[o] = D[f]; Jd[o + 1] = Du[f]; Jd[o + 2] = Dv[f]; Jd[o + 3] = Dx[f]; Jd[o + 4] = Dxx[f]; Jd[o + 5] = Dvx[f]; }
      Jd[js_] = D[FS]; Jd[jsv] = Dv[FS]; Jd[jsx] = Dx[FS]; Jd[jsvx] = Dvx[FS];
      DD Jp[RHS_NJ], o[5]; for (int i = 0; i < jEND; i++) Jp[JI[i]] = DD{Jr[i], Jd[i]};
      rhs_eval(Jp, Dc.KF.data(), x, o);
      Psi[FR * NN + idx] = Dc.du[ab] * o[2].d; Psi[FM * NN + idx] = Dc.du[ab] * o[0].d; Psi[FN * NN + idx] = Dc.du[ab] * o[1].d; Psi[FW * NN + idx] = Dc.du[ab] * o[3].d; Phi[idx] = o[4].d; }
    integrate_d(Dc, Psi, Phi, out);
  };
#endif
  // ---- defect correction
  std::vector<F> G = H.Bf, Gn; double thi = 0, tlo = 0; int nlo = 0;
  for (int outer = 0; outer <= NO; outer++) {
    double t0 = now(); high_map(G, Gn); thi += now() - t0;
    std::vector<F> r(NF * NN); F rmax(0); double gmax = 1e-300;
    for (size_t i = 0; i < NF * NN; i++) { r[i] = Gn[i] - G[i]; F a = r[i].neg() ? -r[i] : r[i]; if (lt(rmax, a)) rmax = a; gmax = std::max(gmax, std::fabs(to_dbl(G[i]))); }
    printf("outer %2d: max|B + I(G) - G| = %.3e (relative %.3e)", outer, to_dbl(rmax), to_dbl(rmax) / gmax);
    if (outer == NO) { printf("\n"); break; }
    // sigma: 2^-sigma <= max|r| < 2^(1-sigma); bit length of the 6-limb integer
    int bl = 0; for (int i = 5; i >= 0; i--) if (rmax.w[i]) { bl = 64 * i + 64 - __builtin_clzll(rmax.w[i]); break; }
    int sigma = 320 + 1 - bl;
#ifdef INNER_DOUBLE
    for (size_t i = 0; i < NN * jEND; i++) Jrd[i] = to_dbl(F()) ;
    { for (size_t i = 0; i < NN * jEND; i++) { FL q = Jref[i]; Jrd[i] = to_dbl(q); } }
    std::vector<double> rt(NF * NN), d(NF * NN), I; for (size_t i = 0; i < NF * NN; i++) rt[i] = to_dbl(shl(r[i], sigma));
    d = rt; double dlast = 0; t0 = now();
    for (int it = 0; it < NI; it++) { tangent_d(d, I); double dm = 0;
      for (size_t i = 0; i < NF * NN; i++) { double nd = rt[i] + I[i]; dm = std::max(dm, std::fabs(nd - d[i])); d[i] = nd; } dlast = dm; nlo++; }
    tlo += now() - t0;
    printf("; sigma %d, last inner change %.2e (scaled)\n", sigma, dlast); fflush(stdout);
    for (size_t i = 0; i < NF * NN; i++) G[i] = G[i] + sar(from_double<6>(d[i]), sigma);
#else
    std::vector<FL> rt(NF * NN), d(NF * NN), I;
    for (size_t i = 0; i < NF * NN; i++) rt[i] = lowof(shl(r[i], sigma));
    d = rt; double dlast = 0;
    t0 = now();
    for (int it = 0; it < NI; it++) {
      tangent_map(d, I); double dm = 0;
      for (size_t i = 0; i < NF * NN; i++) { FL nd = rt[i] + I[i]; dm = std::max(dm, std::fabs(to_dbl(nd - d[i]))); d[i] = nd; }
      dlast = dm; nlo++;
    }
    tlo += now() - t0;
    printf("; sigma %d, last inner change %.2e (scaled)\n", sigma, dlast); fflush(stdout);
    for (size_t i = 0; i < NF * NN; i++) G[i] = G[i] + highof(d[i], sigma);
#endif
  }
  printf("time: %d high maps %.1f s (%.2f s each); %d low tangent sweeps %.1f s (%.2f s each); total %.1f s\n",
         NO + 1, thi, thi / (NO + 1), nlo, tlo, nlo ? tlo / nlo : 0.0, thi + tlo);
  if (doref) { double em = 0, gm = 0; for (size_t i = 0; i < NF * NN; i++) { em = std::max(em, std::fabs(to_dbl(G[i] - toF(Gref[i])))); gm = std::max(gm, std::fabs(to_double(Gref[i]))); }
    printf("against the qd cell: max|G - G_qd| = %.3e (relative %.3e)\n", em, em / gm); }
}
