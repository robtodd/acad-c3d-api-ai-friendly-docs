Representing a formattable unit number's settings, this is the base class for many other formattable unit number measurement.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          Autodesk.Civil.SettingsSettingsAmbientSettingsUnitFormatNumberTUnit, TFormat\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsAngle](SettingsAmbientSettingsAngle.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsDirection](SettingsAmbientSettingsDirection.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsLatLong](SettingsAmbientSettingsLatLong.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsStation](SettingsAmbientSettingsStation.md)\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class SettingsUnitFormatNumber<TUnit, TFormat> : SettingsAmbientSettingsUnitlessNumber
where TUnit : struct, new()
where TFormat : struct, new()
```

#### VB

```
Public MustInherit Class SettingsUnitFormatNumber(Of TUnit As {Structure, New}, TFormat As {Structure, New})
	Inherits SettingsAmbientSettingsUnitlessNumber
```

#### C++

```
generic<typename TUnit, typename TFormat>
where TUnit : value class, gcnew()
where TFormat : value class, gcnew()
public ref class SettingsUnitFormatNumber abstract : public SettingsAmbientSettingsUnitlessNumber
```

#### Type Parameters

TUnit

TFormat

The SettingsAmbientSettingsUnitFormatNumberTUnit, TFormat type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Format](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/775df3d7-2d3f-cadb-3b4e-b6fb9333de5e.htm) | Specifies the format of the measurement. |
|  | [Precision](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Unit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6343dd0d-9b7a-f05b-d1b6-53e885a23de3.htm) | Specifies the unit of the measurement. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
