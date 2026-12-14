# Execute from the project root: gnuplot plots.gp
set datafile separator ','
set datafile missing 'nan'
set terminal pdfcairo enhanced color font ',9' size 3.45in,2.25in
set grid
set key opaque font ',8'
set xlabel 'Time (s)'
set arrow 1 from 120,graph 0 to 120,graph 1 nohead dt 2 lc rgb '#777777'
set output 'figures/levels_gnuplot.pdf'
set ylabel 'Water level (m)'
plot 'data/both.csv' every ::1 using 1:2 w l lw 2 t 'h1', '' every ::1 using 1:3 w l lw 2 t 'h2', '' every ::1 using 1:4 w p pt 7 ps .15 t 'h1 ADC', '' every ::1 using 1:5 w p pt 5 ps .15 t 'h2 ADC'
set output 'figures/flows_gnuplot.pdf'
set ylabel 'Flow (L/min)'
plot 'data/both.csv' every ::1 u 1:6 w steps lw 2 t 'Inlet', '' every ::1 u 1:7 w l lw 2 t 'Intertank', '' every ::1 u 1:8 w l lw 2 t 'Outlet'
set output 'figures/estimator_gnuplot.pdf'
set ylabel 'Conductance ratio'
set yrange [0.35:1.25]
plot 'data/both.csv' every ::1 u 1:9 w steps dt 2 lw 2 t 'True ratio', '' every ::1 u 1:13 w l lw 2 t 'Alpha (30 s)', '' every ::1 u 1:14 w l lw 2 t 'Beta (30 s)', .8 w l dt 3 t 'Threshold'
unset arrow 1
set autoscale y
set output 'figures/rmse_gnuplot.pdf'
set xlabel 'Window (s)'
set ylabel 'Mean RMSE'
set logscale y
plot 'data/summary.csv' u ($1==3?$2:1/0):3 w lp pt 7 lw 2 t 'Alpha', '' u ($1==3?$2:1/0):4 w lp pt 5 lw 2 t 'Beta'
unset output
