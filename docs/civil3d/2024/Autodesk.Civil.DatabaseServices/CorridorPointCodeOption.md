Identifies feature lines by point code name, and allows you to specify whether the feature line will be selected during
export.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCorridorPointCodeOption\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class CorridorPointCodeOption
```

#### VB

```
Public Class CorridorPointCodeOption
```

#### C++

```
public ref class CorridorPointCodeOption
```

The CorridorPointCodeOption type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorPointCodeOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a108db0-2b85-26dc-97c8-b8784b56afba.htm) | Default constructor. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CodeName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf57d0cb-414a-53ef-bf1c-e99e14662974.htm) | Gets or sets the point code name that identifies a feature line for export. |
|  | [Selected](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3dee8da0-d7a8-090e-ecc0-e9d3fac94747.htm) | Gets or sets whether the code is selected for export. |

## Remarks

This class is used by the
[CorridorPointCodeSelector](CorridorPointCodeSelector.md) class to specify the point code name to be selected. The class exposes a
Selected property that
indicates if matching codes should be selected or not.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
