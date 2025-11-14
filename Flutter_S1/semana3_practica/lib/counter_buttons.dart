import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:semana3_practica/counter_provider.dart';



// class CounterButtons extends StatelessWidget {
//   final VoidCallback onIncrement; //método que se puede pasar por parámetro
//   final VoidCallback onDecrement; //método que se puede pasar por parámetro
  
//   const CounterButtons({super.key,
//     required this.onIncrement,
//     required this.onDecrement,
//   });

//   @override
//   Widget build(BuildContext context) {
//     return Row(
//       children: [
//         IconButton(onPressed: onDecrement, icon: Icon(Icons.remove)),
//         SizedBox(width: 16,),
//         IconButton(onPressed: onIncrement, icon: Icon(Icons.add))
//       ],
//     );
//   }
// }


class CounterButtons extends StatelessWidget {
  const CounterButtons({super.key});

  @override
  Widget build(BuildContext context) {
  final counter = context.read<CounterProvider>();
    return Row(
      children: [
        IconButton(onPressed: counter.decrement, icon: Icon(Icons.remove)),
        SizedBox(width: 16,),
        IconButton(onPressed: counter.increment, icon: Icon(Icons.add))
      ],
    );
  }
}