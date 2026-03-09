This extension class extends the interface of the CivilDocument object
to provide methods related to Civil pressure pipe features.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.ApplicationServicesCivilDocumentPressurePipesExtension\
\
\
**Namespace:** [Autodesk.Civil.ApplicationServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public static class CivilDocumentPressurePipesExtension
```

#### VB

```
<ExtensionAttribute>
Public NotInheritable Class CivilDocumentPressurePipesExtension
```

#### C++

```
[ExtensionAttribute]
public ref class CivilDocumentPressurePipesExtension abstract sealed
```

The CivilDocumentPressurePipesExtension type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetPressureNetworkIdFromPipeRunPath](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/92788757-b152-577f-007c-af2d3c46b639.htm) | Gets object id of pressure network from the object id of pipe run path. |
|  | [GetPressureNetworkIdFromPipeRunProfile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/03b3f90a-f947-eefd-806c-c123f3b9d863.htm) | Gets object id of pressure network from the object id of pipe run profile. |
|  | [GetPressurePipeNetworkIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2a2ae551-5034-5836-a11e-4a397869d551.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the PressurePipeNetwork objects in the drawing. |
|  | [IsPressurePlanLayoutActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/50505c77-f5ff-f159-8525-e6a5003d5b49.htm) | Returns true if the pressure plan layout mode is active in the current document. |
|  | [IsPressurePlanLayoutByPathActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1d198846-97c6-0eb4-ba0c-534885f82562.htm) | Returns true if the pressure plan layout by path mode is active in the current document. |
|  | [IsPressureProfileLayoutActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cc0a8555-8ffc-bbee-df27-4be6b821a382.htm) | Returns true if the pressure profile layout mode is active in the current document. |
|  | [IsPressureProfileLayoutByPathActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1b7b2411-5558-3e41-5154-240ed4679b0f.htm) | Returns true if the pressure profile layout by path mode is active in the current document. |
|  | [SetPressurePlanLayoutActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/69b9aa59-8c7f-acbf-57af-9c9e380ff2bc.htm) | Sets pressure plan layout mode active in the current document. |
|  | [SetPressurePlanLayoutByPathActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cac75fda-8e28-5f7f-5493-c110466cbf65.htm) | Sets pressure plan layout by path mode active in the current document. |
|  | [SetPressureProfileLayoutActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dab0c16a-acf9-8dd7-8db7-38bd4c2a3f76.htm) | Sets pressure profile layout mode active in the current document. |
|  | [SetPressureProfileLayoutByPathActive](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/90aaa50b-0a22-6740-c45f-ed0d0a2f1311.htm) | Sets pressure profile layout by path mode active in the current document. |

## See Also

#### Reference

[Autodesk.Civil.ApplicationServices Namespace](_index.md)
