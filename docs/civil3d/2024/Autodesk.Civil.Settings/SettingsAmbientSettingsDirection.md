Specifies how to display directions.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitFormatNumber](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)[AngleUnitType](../Autodesk.Civil/AngleUnitType.md), [AngleFormatType](../Autodesk.Civil/AngleFormatType.md)\
            Autodesk.Civil.SettingsSettingsAmbientSettingsDirection\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsDirection : SettingsAmbientSettingsUnitFormatNumber<AngleUnitType, AngleFormatType>
```

#### VB

```
Public NotInheritable Class SettingsDirection
	Inherits SettingsAmbientSettingsUnitFormatNumber(Of AngleUnitType, AngleFormatType)
```

#### C++

```
public ref class SettingsDirection sealed : public SettingsAmbientSettingsUnitFormatNumber<AngleUnitType, AngleFormatType>
```

The SettingsAmbientSettingsDirection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BearingQuadrant](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/032aa92e-d751-b6eb-ca3a-42189d8fa98a.htm) | Specifies which bearing quadrant to use. |
|  | [Capitalization](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9aefa820-fa43-20ac-b3c8-9725ad8718e2.htm) | Specifies how to display direction names. |
|  | [Direction](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e266000-639d-6e7d-b76a-c1138ce8253c.htm) | Specifies how to display directions. |
|  | [DropDecimalForWholeNumbers](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4e34424d-58cd-2610-d6d1-6e0fb86247c6.htm) | Specifies whether to display whole numbers with zeros after decimals: Yes (example: North 90.00), No (example: North 90) |
|  | [DropLeadingZerosForDegrees](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c635e314-d8c3-d413-e0f9-41fe02b8a3d6.htm) | Drops leading zeros before values less than 10. |
|  | [Format](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/775df3d7-2d3f-cadb-3b4e-b6fb9333de5e.htm) | Specifies the format of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |
|  | [MeasurementType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cc1e9b8b-5cf5-d619-a5e9-4479435d318e.htm) | Specifies how to calculate the direction of a vector. |
|  | [Precision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Unit](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6343dd0d-9b7a-f05b-d1b6-53e885a23de3.htm) | Specifies the unit of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
