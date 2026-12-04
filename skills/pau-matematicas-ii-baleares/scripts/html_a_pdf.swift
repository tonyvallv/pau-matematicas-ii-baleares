// Convierte un examen HTML de la plantilla (una <div class="pagina"> por hoja) en un PDF A4 vectorial.
// Usa el motor de Safari (WebKit), que viene con macOS: no hace falta instalar nada.
//
// Uso:  swift html_a_pdf.swift examen.html [salida.pdf]
// (Si no se indica salida, se crea junto al HTML con extensión .pdf.)
// Necesita conexión a internet para cargar KaTeX desde la CDN.

import AppKit
import WebKit

let args = CommandLine.arguments
guard args.count >= 2 else {
    FileHandle.standardError.write("Uso: swift html_a_pdf.swift examen.html [salida.pdf]\n".data(using: .utf8)!)
    exit(2)
}
let entrada = URL(fileURLWithPath: args[1]).standardizedFileURL
let salida = args.count >= 3
    ? URL(fileURLWithPath: args[2]).standardizedFileURL
    : entrada.deletingPathExtension().appendingPathExtension("pdf")

let anchoA4: CGFloat = 595.28, altoA4: CGFloat = 841.89

func fallar(_ msg: String) -> Never {
    FileHandle.standardError.write(("ERROR: " + msg + "\n").data(using: .utf8)!)
    exit(1)
}

final class Conversor: NSObject, WKNavigationDelegate {
    let web: WKWebView
    var paginas: [CGRect] = []
    var pdfs: [Data] = []
    var intentos = 0

    override init() {
        web = WKWebView(frame: NSRect(x: 0, y: 0, width: 1000, height: 1400))
        super.init()
        web.navigationDelegate = self
    }

    func empezar() {
        web.loadFileURL(entrada, allowingReadAccessTo: entrada.deletingLastPathComponent())
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) { fallar(error.localizedDescription) }
    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) { fallar(error.localizedDescription) }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) { esperarFormulas() }

    // Espera a que KaTeX haya renderizado las fórmulas y a que carguen las fuentes.
    func esperarFormulas() {
        let js = """
        (function(){
          var html = document.body.innerHTML;
          var pendientes = /\\\\\\(|\\\\\\[/.test(document.body.innerText);
          return JSON.stringify({katex: typeof window.katex !== 'undefined', pendientes: pendientes,
                                 fuentes: document.fonts.status, errores: document.querySelectorAll('.katex-error').length});
        })()
        """
        web.evaluateJavaScript(js) { res, _ in
            let s = (res as? String) ?? "{}"
            let listo = s.contains("\"katex\":true") && s.contains("\"pendientes\":false") && s.contains("\"fuentes\":\"loaded\"")
            self.intentos += 1
            if listo {
                if !s.contains("\"errores\":0") { print("AVISO: hay fórmulas con error de KaTeX: \(s)") }
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.4) { self.prepararPaginas() }
            } else if self.intentos > 60 {
                fallar("KaTeX no terminó de renderizar (¿sin conexión a internet?). Estado: \(s)")
            } else {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.25) { self.esperarFormulas() }
            }
        }
    }

    // Aplica el aspecto de impresión y mide cada hoja.
    func prepararPaginas() {
        let js = """
        (function(){
          var st = document.createElement('style');
          st.textContent = 'html,body{background:#fff!important;margin:0!important}' +
            '.pagina{margin:0 auto!important;box-shadow:none!important;outline:none!important}';
          document.head.appendChild(st);
          var ps = Array.prototype.slice.call(document.querySelectorAll('.pagina'));
          var desb = [];
          ps.forEach(function(p,i){ if (p.scrollHeight > p.clientHeight + 1) desb.push(i+1); });
          return JSON.stringify({alto: document.documentElement.scrollHeight, desbordadas: desb,
            rects: ps.map(function(p){ var r = p.getBoundingClientRect(); return [r.left + scrollX, r.top + scrollY, r.width, r.height]; })});
        })()
        """
        web.evaluateJavaScript(js) { res, err in
            guard let s = res as? String, let d = s.data(using: .utf8),
                  let obj = try? JSONSerialization.jsonObject(with: d) as? [String: Any],
                  let rects = obj["rects"] as? [[Double]], let alto = obj["alto"] as? Double else {
                fallar("No se pudieron medir las páginas: \(String(describing: err))")
            }
            if rects.isEmpty { fallar("El HTML no contiene ninguna <div class=\"pagina\">") }
            if let desb = obj["desbordadas"] as? [Int], !desb.isEmpty {
                print("AVISO: páginas desbordadas (el contenido sobrante se pierde): \(desb)")
            }
            self.paginas = rects.map { CGRect(x: $0[0], y: $0[1], width: $0[2], height: $0[3]) }
            self.web.setFrameSize(NSSize(width: 1000, height: alto + 10))
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.4) { self.capturar(0) }
        }
    }

    func capturar(_ i: Int) {
        if i == paginas.count { escribir(); return }
        let cfg = WKPDFConfiguration()
        cfg.rect = paginas[i]
        web.createPDF(configuration: cfg) { result in
            switch result {
            case .success(let data): self.pdfs.append(data); self.capturar(i + 1)
            case .failure(let e): fallar("No se pudo crear la página \(i + 1): \(e.localizedDescription)")
            }
        }
    }

    // Une las hojas escalándolas a A4 exacto (sigue siendo vectorial: el texto se puede seleccionar).
    func escribir() {
        var caja = CGRect(x: 0, y: 0, width: anchoA4, height: altoA4)
        guard let ctx = CGContext(salida as CFURL, mediaBox: &caja, nil) else { fallar("No se puede escribir \(salida.path)") }
        for data in pdfs {
            guard let prov = CGDataProvider(data: data as CFData), let doc = CGPDFDocument(prov), let pag = doc.page(at: 1) else { continue }
            let r = pag.getBoxRect(.mediaBox)
            ctx.beginPDFPage([kCGPDFContextMediaBox as String: NSValue(rect: caja)] as CFDictionary)
            ctx.scaleBy(x: anchoA4 / r.width, y: altoA4 / r.height)
            ctx.translateBy(x: -r.origin.x, y: -r.origin.y)
            ctx.drawPDFPage(pag)
            ctx.endPDFPage()
        }
        ctx.closePDF()
        print("PDF creado: \(salida.path) (\(pdfs.count) páginas A4)")
        exit(0)
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
let conversor = Conversor()
conversor.empezar()
DispatchQueue.main.asyncAfter(deadline: .now() + 60) { fallar("Tiempo de espera agotado (60 s)") }
app.run()
