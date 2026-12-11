P0=lambda t:f'<p style="text-align: justify;margin:0;">{t}</p>'
P=lambda t:f'<p style="text-align: justify;margin:6px 0 0;">{t}</p>'
E=lambda t:f'<div class="eis-eq-center" style="margin:0 0 4px;">$${t}$$</div>'
LIM='Να υπολογιστεί το όριο'
S={
'c4#43':P0(LIM)+E(r'\lim_{x\to+\infty}\dfrac{2020x}{x+\dfrac{\sqrt[2020]{x}}{x+\dfrac{\sqrt[2020]{x}}{x+\cdots}}}.'),
'c5#6':P0(LIM)+E(r'\lim_{x\to 0^{+}}\left(x^{x^{x}}-x^{x}\right).'),
'c8#0':P0('Δίνονται οι συναρτήσεις $f(x)=2x^2+1$ και $g(x)=-4x^2$, $x\\in\\mathbb{R}$. Να βρεθεί η $f\\big(g(f(x))\\big)$.'),
'c8#7':P0('Αν $f(x)=\\sqrt{4x^2-1}$, να λυθεί η εξίσωση')+E(r'\underbrace{f(f(\cdots f}_{2017\ \text{φορές}}(x)\cdots))=x.'),
'c8#8':P0('Είναι ο αριθμός $\\pi^{3,14}$ μεγαλύτερος από τον $3,14^{\\pi}$; Ναι ή όχι;'),
'c8#9':P0('Να βρεθεί η παράγωγος της συνάρτησης')+E(r'f(x)=e^{\left(x^2\right)^{x^2}},\quad x\neq 0.'),
'c8#28':P0('Δίνεται συνάρτηση $f:\\mathbb{R}\\to\\mathbb{R}$ με $f(1)=1$, για την οποία ισχύουν')+E(r'f(x+y)-f(x)-f(y)=2xy\ \ \text{για κάθε}\ x,y\in\mathbb{R}')+E(r'f\!\left(\frac{1}{x}\right)=\frac{f(x)}{x^4}\ \ \text{για κάθε}\ x\neq 0.')+P('Να υπολογιστεί το $f(\\sqrt{2017})$.'),
'c8#43':P0(LIM)+E(r'\lim_{x\to+\infty}\sqrt[x]{\cos x}.'),
'c3#32':P0('Να υπολογιστεί το ολοκλήρωμα')+E(r'\int_{\int_0^2 x^3\,dx}^{\int_0^3 x^2\,dx} 2x\,dx.'),
'c7#11':P0(LIM)+E(r'\lim_{x\to 2}\dfrac{\sqrt[3]{3x^4-16x^3+24x^2-16}}{\sqrt{x^5-9x^4+32x^3-56x^2+48x-16}}.'),
'c7#30':P0('Ποιος αριθμός είναι μεγαλύτερος, ο $e^{\\pi}$ ή ο $\\pi^{e}$;'),
'c7#42':P0('<b>Θέμα 3ο</b> (Δημήτρης Σπαθάρας)')+P('Δίνεται η συνάρτηση $f:\\mathbb{R}\\to\\mathbb{R}$, η οποία είναι δύο φορές παραγωγίσιμη με συνεχή δεύτερη παράγωγο και ισχύει ότι:')
 +P('• $f(\\mathbb{R})=\\mathbb{R}$')+P('• $\\displaystyle\\lim_{x\\to1}\\frac{f(x)-x}{1-e^{x-1}}=2$')+P('• $f\\big(f(x)\\big)+e^{2-x}=x+e^{f(x)}$, για κάθε $x\\in\\mathbb{R}$.')
 +P('<b>Δ1)</b> Να δείξετε ότι: α) $f(1)=1$ και $f\'(1)=-1$, β) $\\displaystyle\\int_0^1\\frac{f(x)-f\'\'(x)}{e^x}\\,dx=f\'(0)+f(0)$.')
 +P('<b>Δ2)</b> Να δείξετε ότι: α) η $f$ δεν παρουσιάζει τοπικά ακρότατα στο $\\mathbb{R}$, β) η $f$ είναι γνησίως φθίνουσα στο $\\mathbb{R}$.')
 +P('<b>Δ3)</b> Να βρείτε το $\\displaystyle\\lim_{x\\to+\\infty}\\frac{ημf(x)+συνf(x)}{f(x)}$.')
 +P('<b>Δ4)</b> Να δείξετε ότι $\\displaystyle\\int_0^{\\frac{\\pi}{4}}\\frac{f(εφx)}{συν^2x}\\,dx>1$.'),
}
