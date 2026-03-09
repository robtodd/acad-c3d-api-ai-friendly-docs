Specifies how to display latitude and longitude.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitFormatNumber](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)[AngleUnitType](../Autodesk.Civil/AngleUnitType.md), [AngleFormatType](../Autodesk.Civil/AngleFormatType.md)\
            Autodesk.Civil.SettingsSettingsAmbientSettingsLatLong\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsLatLong : SettingsAmbientSettingsUnitFormatNumber<AngleUnitType, AngleFormatType>
```

#### VB

```
Public NotInheritable Class SettingsLatLong
	Inherits SettingsAmbientSettingsUnitFormatNumber(Of AngleUnitType, AngleFormatType)
```

#### C++

```
public ref class SettingsLatLong sealed : public SettingsAmbientSettingsUnitFormatNumber<AngleUnitType, AngleFormatType>
```

The SettingsAmbientSettingsLatLong type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Capitalization](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2ae5c959-9bcc-11e8-a0fc-043d3cf719cd.htm) | Specifies how to display direction names. |
|  | [Direction](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/425363c3-a463-8a76-0c6a-f45f83183c5a.htm) | Specifies the format of lat/long labels. |
|  | [DropDecimalForWholeNumbers](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ea5ebf2b-0321-160c-f486-3ad663b3818e.htm) | Specifies whether to display whole numbers with zeros after decimals: Yes (example: North 90.00), No (example: North 90) |
|  | [DropLeadingZerosForDegrees](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9b19e865-cf18-6fb9-c026-d02cf4baed6d.htm) | Drops leading zeros before values less than 10. |
|  | [Format](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/775df3d7-2d3f-cadb-3b4e-b6fb9333de5e.htm) | Specifies the format of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |
|  | [Precision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Unit](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6343dd0d-9b7a-f05b-d1b6-53e885a23de3.htm) | Specifies the unit of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
