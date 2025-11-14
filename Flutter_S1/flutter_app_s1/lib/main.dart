import 'dart:math';

import 'package:flutter/material.dart';

void main() {
  runApp(ApplicacionLanzadorDatos());
}

class ApplicacionLanzadorDatos extends StatelessWidget {
  const ApplicacionLanzadorDatos({super.key});

  
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Lanzador de Datos',
      home:  PantallaDado(),
    );
  }
}


class PantallaDado extends StatefulWidget{
  const PantallaDado({super.key});

  @override
  State<StatefulWidget> createState() => _PantallaDadoState();
}

class _PantallaDadoState extends State<PantallaDado>{
  int numeroDado = 1;

  final Random _random = Random();

  void lanzarDado(){
    setState(() {
      numeroDado = _random.nextInt(6) + 1;
      print('Número del dado: $numeroDado');
    });
    
  }



  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Lanzador de Datos'),
        backgroundColor: Colors.red,
      ),
      body: Column(
        children: [
          Image.asset('images/dice-$numeroDado.png', width: 280, height: 280,),
          ElevatedButton.icon( onPressed: lanzarDado, label: Text('Lanzar Dado'),
          )
        ],
      ),
    );
  }
}