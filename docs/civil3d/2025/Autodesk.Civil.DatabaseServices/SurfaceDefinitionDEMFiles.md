This class encapsulates the DEMfile operation list on a surface.

## Inheritance Hierarchy

SystemObject\
  SurfaceDefinitionBase[SurfaceOperationAddDEMFile](SurfaceOperationAddDEMFile.md)\
    Autodesk.Civil.DatabaseServicesSurfaceDefinitionDEMFiles\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceDefinitionDEMFiles : SurfaceDefinitionBase<SurfaceOperationAddDEMFile>
```

#### VB

```
Public NotInheritable Class SurfaceDefinitionDEMFiles
	Inherits SurfaceDefinitionBase(Of SurfaceOperationAddDEMFile)
```

#### C++

```
public ref class SurfaceDefinitionDEMFiles sealed : public SurfaceDefinitionBase<SurfaceOperationAddDEMFile^>
```

The SurfaceDefinitionDEMFiles type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddDEMFile(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/329675a4-791b-deb3-16d9-15a0859d6cd7.htm) | Adds DEM file data to a surface. |
|  | [AddDEMFile(String, Boolean, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5451f760-0696-c4fd-ba33-84eb9d9088a2.htm) | Adds DEM file data to a surface with custom null elevation information. |
|  | [AddDEMFile(String, String, Boolean, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce770176-06f9-9b10-03bb-d68036f2abd9.htm) | Adds DEM file data to a surface with custom null elevation and coordinate system information. |

## Remarks

The TinSurface.DEMFilesDefinition property is an instance of this class.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
