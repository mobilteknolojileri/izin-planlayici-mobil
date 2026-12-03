import 'package:flutter/services.dart';

/// Keeps a decimal number field to digits and the decimal comma.
///
/// Number keyboards show a point next to the comma. A typed or pasted point
/// becomes a comma instead of being dropped, because dropping it silently
/// turned "1.5" into "15".
class DecimalCommaFormatter extends TextInputFormatter {
  /// Creates the formatter.
  const new();

  static final _digitsAndComma = FilteringTextInputFormatter.allow(
    RegExp('[0-9,]'),
  );

  @override
  TextEditingValue formatEditUpdate(
    TextEditingValue oldValue,
    TextEditingValue newValue,
  ) => _digitsAndComma.formatEditUpdate(
    oldValue,
    // Same length, so the selection still points at the same characters.
    newValue.copyWith(text: newValue.text.replaceAll('.', ',')),
  );
}
