import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:izin_planla/ui/core/decimal_comma_formatter.dart';

void main() {
  const formatter = DecimalCommaFormatter();

  TextEditingValue format(String text) => formatter.formatEditUpdate(
    TextEditingValue.empty,
    TextEditingValue(
      text: text,
      selection: TextSelection.collapsed(offset: text.length),
    ),
  );

  test('a point becomes the decimal comma', () {
    expect(format('1.5').text, '1,5');
    expect(format('7.5').selection, const TextSelection.collapsed(offset: 3));
  });

  test('digits and the comma pass unchanged', () {
    expect(format('12').text, '12');
    expect(format('2,5').text, '2,5');
  });

  test('other characters are dropped', () {
    expect(format('1 5-a').text, '15');
    expect(format('-3').selection, const TextSelection.collapsed(offset: 1));
  });
}
