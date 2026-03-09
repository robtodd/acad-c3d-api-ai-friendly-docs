Specifies how to display linear features that use station or chainage.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitFormatNumber](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)[LinearUnitType](../Autodesk.Civil/LinearUnitType.md), [StationFormatType](../Autodesk.Civil/StationFormatType.md)\
            Autodesk.Civil.SettingsSettingsAmbientSettingsStation\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SettingsStation : SettingsAmbientSettingsUnitFormatNumber<LinearUnitType, StationFormatType>
```

#### VB

```
Public NotInheritable Class SettingsStation
	Inherits SettingsAmbientSettingsUnitFormatNumber(Of LinearUnitType, StationFormatType)
```

#### C++

```
public ref class SettingsStation sealed : public SettingsAmbientSettingsUnitFormatNumber<LinearUnitType, StationFormatType>
```

The SettingsAmbientSettingsStation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DropDecimalForWholeNumbers](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dead562e-c3a4-8313-b68d-aa8f1c3fe434.htm) | Specifies whether to display whole numbers with zeros after decimals: Yes (example: North 90.00), No (example: North 90) |
|  | [DropLeadingZerosRightOfStationCharacter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/83c09fe1-a41b-ffd8-7f5b-770b785f9647.htm) | Drops leading zeros before the station character for whole number station values. |
|  | [Format](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/775df3d7-2d3f-cadb-3b4e-b6fb9333de5e.htm) | Specifies the format of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |
|  | [MinimumDisplayWidth](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/83aa25fd-ca3f-ba31-4fd9-fa35eecb079e.htm) | Specifies the minimum display width for the station value, which allows leading zeros to be added if necessary. For example, assuming a minimum display width of 10 and a precision of 2, a station value of 1234.234 would be displayed as 0012+34.23. |
|  | [Precision](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [StationDelimiterCharacter](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b6411771-9d27-c0f2-c635-665c4a201000.htm) | Specifies the separator character used to display stations. |
|  | [StationDelimiterPosition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0bdfed89-ea89-c1e2-8955-981a2653c7b9.htm) | Specifies the scale to use for major stations. |
|  | [Unit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6343dd0d-9b7a-f05b-d1b6-53e885a23de3.htm) | Specifies the unit of the measurement.  (Inherited from [SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
