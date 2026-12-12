import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_file_dialog/flutter_file_dialog.dart';
import 'package:flutter_inappwebview/flutter_inappwebview.dart';

/// Puerto fijo: las canciones se guardan en el almacenamiento de http://localhost:PORT.
/// Si se cambia, la app deja de ver las canciones guardadas. No cambiarlo nunca.
const port = 47123;

const fogon = Color(0xFF264653);
const crema = Color(0xFFF6F1E7);

final server = InAppLocalhostServer(documentRoot: 'assets/web', port: port);

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await server.start();
  SystemChrome.setSystemUIOverlayStyle(const SystemUiOverlayStyle(
    statusBarColor: fogon,
    statusBarIconBrightness: Brightness.light,
    statusBarBrightness: Brightness.dark,
  ));
  runApp(const RasgueoApp());
}

class RasgueoApp extends StatelessWidget {
  const RasgueoApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Rasgueo',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: fogon), scaffoldBackgroundColor: crema),
      home: const WebShell(),
    );
  }
}

class WebShell extends StatefulWidget {
  const WebShell({super.key});

  @override
  State<WebShell> createState() => _WebShellState();
}

class _WebShellState extends State<WebShell> {
  InAppWebViewController? _web;

  /// La web pide guardar un archivo (backup .json o imagen .png): se abre "Guardar como" del sistema.
  Future<bool> _saveFile(List<dynamic> args) async {
    final a = Map<String, dynamic>.from(args.first as Map);
    final bytes = base64Decode(a['base64'] as String);
    final path = await FlutterFileDialog.saveFile(
      params: SaveFileDialogParams(data: bytes, fileName: a['name'] as String),
    );
    return path != null;
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      // el boton "atras" de Android vuelve dentro de la app (de la hoja a la lista) antes de salir
      onPopInvokedWithResult: (didPop, _) async {
        if (didPop) return;
        final web = _web;
        if (web != null && await web.canGoBack()) {
          await web.goBack();
        } else {
          await SystemNavigator.pop();
        }
      },
      child: Scaffold(
        backgroundColor: fogon,
        body: SafeArea(
          bottom: false,
          child: ColoredBox(
            color: crema,
            child: InAppWebView(
              initialUrlRequest: URLRequest(url: WebUri('http://localhost:$port/index.html')),
              initialSettings: InAppWebViewSettings(
                // la hoja maneja el zoom con dos dedos por su cuenta
                supportZoom: false,
                builtInZoomControls: false,
                displayZoomControls: false,
                transparentBackground: true,
                disallowOverScroll: true,
                useShouldOverrideUrlLoading: true,
                allowsBackForwardNavigationGestures: false,
                mediaPlaybackRequiresUserGesture: true,
                // reconocimiento de letra: llama a inputtools.google.com
                mixedContentMode: MixedContentMode.MIXED_CONTENT_COMPATIBILITY_MODE,
              ),
              onWebViewCreated: (c) {
                _web = c;
                c.addJavaScriptHandler(handlerName: 'saveFile', callback: _saveFile);
              },
              // los enlaces externos se quedan afuera: la app solo muestra Rasgueo
              shouldOverrideUrlLoading: (c, action) async {
                final host = action.request.url?.host;
                return host == 'localhost' ? NavigationActionPolicy.ALLOW : NavigationActionPolicy.CANCEL;
              },
            ),
          ),
        ),
      ),
    );
  }
}
