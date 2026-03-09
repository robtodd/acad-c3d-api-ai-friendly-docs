Representing a formattable number's settings, this is the base class for many other formattable number measurement.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          Autodesk.Civil.SettingsSettingsAmbientSettingsFormatNumberTFormat\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsGrade](SettingsAmbientSettingsGrade.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsGradeSlope](SettingsAmbientSettingsGradeSlope.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsSlope](SettingsAmbientSettingsSlope.md)\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class SettingsFormatNumber<TFormat> : SettingsAmbientSettingsUnitlessNumber
where TFormat : struct, new()
```

#### VB

```
Public MustInherit Class SettingsFormatNumber(Of TFormat As {Structure, New})
	Inherits SettingsAmbientSettingsUnitlessNumber
```

#### C++

```
generic<typename TFormat>
where TFormat : value class, gcnew()
public ref class SettingsFormatNumber abstract : public SettingsAmbientSettingsUnitlessNumber
```

#### Type Parameters

TFormat

The SettingsAmbientSettingsFormatNumberTFormat type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Format](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02ec4d78-b61f-adc5-68d4-c59d345a1f72.htm) | Specifies the format of the measurement. |
|  | [Precision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
