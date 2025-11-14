import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:semana3_practica/counter_page.dart';
import 'package:semana3_practica/counter_provider.dart';

void main() {
  // runApp(MyApp());
  runApp(
    MultiProvider(
      providers: [
        ChangeNotifierProvider(
          create: (_) => CounterProvider(),
        ),
      ],
      child: MyApp(),
    ),
  );
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Demo',
      theme: ThemeData(useMaterial3: true, colorSchemeSeed: Colors.blue),
      // home
      home: CounterPage(),
    );
  }
}
