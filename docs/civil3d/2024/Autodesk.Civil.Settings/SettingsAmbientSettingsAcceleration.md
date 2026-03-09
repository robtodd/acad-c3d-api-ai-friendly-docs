Specifies how to display acceleration.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitNumber](SettingsAmbientSettingsUnitNumberTUnit.md)[AccelerationUnitType](../Autodesk.Civil/AccelerationUnitType.md)\
            Autodesk.Civil.SettingsSettingsAmbientSettingsAcceleration\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsAcceleration : SettingsAmbientSettingsUnitNumber<AccelerationUnitType>
```

#### VB

```
Public NotInheritable Class SettingsAcceleration
	Inherits SettingsAmbientSettingsUnitNumber(Of AccelerationUnitType)
```

#### C++

```
public ref class SettingsAcceleration sealed : public SettingsAmbientSettingsUnitNumber<AccelerationUnitType>
```

The SettingsAmbientSettingsAcceleration type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Precision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Unit](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/58efebc6-c3f1-ba7d-5b71-be0b5af91bc6.htm) | Specifies the unit of the measurement.  (Inherited from [SettingsAmbientSettingsUnitNumberTUnit](SettingsAmbientSettingsUnitNumberTUnit.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
