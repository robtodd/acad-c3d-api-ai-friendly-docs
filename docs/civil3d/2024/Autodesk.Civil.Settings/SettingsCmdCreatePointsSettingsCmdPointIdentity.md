Settings that specify defaults for Point Identity.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreatePointsSettingsCmdPointIdentity\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsCmdPointIdentity : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdPointIdentity
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdPointIdentity sealed : public TreeOidWrapper
```

The SettingsCmdCreatePointsSettingsCmdPointIdentity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AssignPointNamesOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b49e76b7-9911-0fe9-c9b5-7efd839ce50a.htm) | Specifies how point numbers are assigned, when requried, when importing points from a file. |
|  | [ForceNames](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02b401db-e07d-1e4d-bcc0-d3a48ff1a54c.htm) | Specifies whether to force point names to contain a value. |
|  | [HandleSuppliedPointNumbersOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9cbab855-0c78-74fc-a13d-795add0adb92.htm) | Specifies how point numbers are handled when importing points from a file. |
|  | [NextPointNumber](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2ee47698-0bd0-74cc-1b96-d8b37fa6cc35.htm) | Specifies the next point number to be created. |
|  | [PointNumberOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/09cd6845-6f48-329e-8751-d0966db41387.htm) | Specifies the number from which the imported point numbers will be offset. |
|  | [ResolveDuplicatePointNamesOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fc1ea85d-079e-112b-3a23-c2f37f295798.htm) | Specifies how duplicate point names are resolved when importing points from a file. |
|  | [ResolveDuplicatePointNumbersOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d61ccd6d-9022-c7ae-cae1-405c97e5029f.htm) | Specifies how duplicate point numbers are resolved when importing points from a file. |
|  | [StartPointNumber](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c1c03df1-ac2c-cd24-1e27-14e9457f9d6d.htm) | Specifies the number at which the imported point numbers will start from. |
|  | [UseSequentialNumbering](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9b69b5c1-ca14-5d91-4453-8fa35b2a0c03.htm) | Specifies whether to use sequential point numbering when creating points. |

## Remarks

These settings apply to points that are imported and that do not have point numbers.

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
