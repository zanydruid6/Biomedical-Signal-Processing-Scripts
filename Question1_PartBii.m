f = 0.1;
omega = 2 * pi * f;
R = 820e3;
C = 2.2e-6;
G = (j * omega * R * C) / (1 + j * omega * R * C);
magnitude = abs(G);
phase = angle(G) * 180/pi; % Convert to degrees