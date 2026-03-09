Representing a unit number's settings, this is the base class for many other unit number based measurement

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          Autodesk.Civil.SettingsSettingsAmbientSettingsUnitNumberTUnit\
            [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class SettingsUnitNumber<TUnit> : SettingsAmbientSettingsUnitlessNumber
where TUnit : struct, new()
```

#### VB

```
Public MustInherit Class SettingsUnitNumber(Of TUnit As {Structure, New})
	Inherits SettingsAmbientSettingsUnitlessNumber
```

#### C++

```
generic<typename TUnit>
where TUnit : value class, gcnew()
public ref class SettingsUnitNumber abstract : public SettingsAmbientSettingsUnitlessNumber
```

#### Type Parameters

TUnit

The SettingsAmbientSettingsUnitNumberTUnit type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Precision](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Sign](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative.  (Inherited from [SettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)) |
|  | [Unit](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/58efebc6-c3f1-ba7d-5b71-be0b5af91bc6.htm) | Specifies the unit of the measurement. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber](SettingsAmbientSettingsUnitlessNumber.md)\
          Autodesk.Civil.SettingsSettingsAmbientSettingsUnitNumberTUnit\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsAcceleration](SettingsAmbientSettingsAcceleration.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsArea](SettingsAmbientSettingsArea.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsCoordinate](SettingsAmbientSettingsCoordinate.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsDimension](SettingsAmbientSettingsDimension.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsDistance](SettingsAmbientSettingsDistance.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsElevation](SettingsAmbientSettingsElevation.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsGridCoordinate](SettingsAmbientSettingsGridCoordinate.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsPressure](SettingsAmbientSettingsPressure.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsSpeed](SettingsAmbientSettingsSpeed.md)\
            [Autodesk.Civil.SettingsSettingsAmbientSettingsVolume](SettingsAmbientSettingsVolume.md)\
