Representing a unitless number's settings, this is the base class for many other number based measurement

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsAmbientSettingsUnitlessNumber\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsFormatNumberTFormat](SettingsAmbientSettingsFormatNumberTFormat.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitFormatNumberTUnit, TFormat](SettingsAmbientSettingsUnitFormatNumberTUnit_TFormat.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitless](SettingsAmbientSettingsUnitless.md)\
          [Autodesk.Civil.SettingsSettingsAmbientSettingsUnitNumberTUnit](SettingsAmbientSettingsUnitNumberTUnit.md)\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class SettingsUnitlessNumber : TreeOidWrapper
```

#### VB

```
Public MustInherit Class SettingsUnitlessNumber
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsUnitlessNumber abstract : public TreeOidWrapper
```

The SettingsAmbientSettingsUnitlessNumber type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Precision](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce45ae9c-7075-c38f-cec0-ff17b1b95c9b.htm) | Specifies the number of digits to show to the right of the decimal. |
|  | [Rounding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/57d74bb6-aa0d-be5b-dfae-1ee8c2a073bb.htm) | Specifies how numbers are rounded up or down to the number of decimal places specified in Precision. |
|  | [Sign](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/488cf066-a656-f9c3-bec7-46ba00e683a0.htm) | Specifies how to mark numbers as positive or negative. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
