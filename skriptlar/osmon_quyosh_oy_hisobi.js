  // Quyosh va Oy o'rni (Meeus, qisqartirilgan qatorlar). Natija: sanaga keltirilgan ra/dec (daraja), Oy uchun masofa (km).
  sunMoon(jd) {
    const r = Math.PI / 180, n = jd - 2451545, T = n / 36525;
    const sn = (x) => Math.sin(x * r), cs = (x) => Math.cos(x * r);
    const eps = 23.439291 - 0.0130042 * T;
    const L = 280.460 + 0.9856474 * n, g = 357.528 + 0.9856003 * n;
    const ls = L + 1.915 * sn(g) + 0.020 * sn(2 * g);
    const sun = { ra: Math.atan2(cs(eps) * sn(ls), cs(ls)) / r, dec: Math.asin(sn(eps) * sn(ls)) / r };
    const Lp = 218.3164477 + 481267.88123421 * T, D = 297.8501921 + 445267.1114034 * T, M = 357.5291092 + 35999.0502909 * T;
    const Mp = 134.9633964 + 477198.8675055 * T, F = 93.2720950 + 483202.0175233 * T;
    const lam = Lp + 6.288774 * sn(Mp) + 1.274027 * sn(2 * D - Mp) + 0.658314 * sn(2 * D) + 0.213618 * sn(2 * Mp) - 0.185116 * sn(M) - 0.114332 * sn(2 * F)
      + 0.058793 * sn(2 * D - 2 * Mp) + 0.057066 * sn(2 * D - M - Mp) + 0.053322 * sn(2 * D + Mp) + 0.045758 * sn(2 * D - M) - 0.040923 * sn(M - Mp) - 0.034720 * sn(D) - 0.030383 * sn(M + Mp);
    const bet = 5.128122 * sn(F) + 0.280602 * sn(Mp + F) + 0.277693 * sn(Mp - F) + 0.173237 * sn(2 * D - F) + 0.055413 * sn(2 * D - F + Mp) + 0.046271 * sn(2 * D - F - Mp) + 0.032573 * sn(2 * D + F) + 0.017198 * sn(2 * Mp + F);
    const dist = 385000.56 - 20905.355 * cs(Mp) - 3699.111 * cs(2 * D - Mp) - 2955.968 * cs(2 * D) - 569.925 * cs(2 * Mp);
    const moon = {
      ra: Math.atan2(sn(lam) * cs(eps) - Math.tan(bet * r) * sn(eps), cs(lam)) / r,
      dec: Math.asin(sn(bet) * cs(eps) + cs(bet) * sn(eps) * sn(lam)) / r, dist: dist
    };
    sun.ra = (sun.ra + 360) % 360; moon.ra = (moon.ra + 360) % 360;
    const cpsi = sn(sun.dec) * sn(moon.dec) + cs(sun.dec) * cs(moon.dec) * cs(sun.ra - moon.ra);
    const psi = Math.acos(Math.max(-1, Math.min(1, cpsi)));
    const phaseAngle = Math.atan2(149597870 * Math.sin(psi), dist - 149597870 * Math.cos(psi)) / r;
    return { sun: sun, moon: moon, phaseAngle: phaseAngle };
  }

  // Ko'rinadigan balandlik: Oy uchun parallaks, ikkalasi uchun refraksiya (daraja)
  apparent(altRad, distKm) {
    let h = altRad * 180 / Math.PI;
    if (distKm) h -= Math.asin(6378.14 / distKm) * 180 / Math.PI * Math.cos(altRad);
    if (h > -2) h += 1.02 / Math.tan((h + 10.3 / (h + 5.11)) * Math.PI / 180) / 60;
    return h;
  }

  computeBodies() {
    const e = this.sunMoon(this.jd);
    const s = this.altaz(e.sun.ra, e.sun.dec, false), m = this.altaz(e.moon.ra, e.moon.dec, false);
    return {
      sun: { alt: this.apparent(s[0], 0), az: s[1] * 180 / Math.PI, ra: e.sun.ra, dec: e.sun.dec },
      moon: { alt: this.apparent(m[0], e.moon.dist), az: m[1] * 180 / Math.PI, ra: e.moon.ra, dec: e.moon.dec },
      phaseAngle: e.phaseAngle
    };
  }

