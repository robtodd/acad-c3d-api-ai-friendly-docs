Specifies grading criteria (a projection method and target) to create a finished grading surface.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesGradingCriteria\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class GradingCriteria : StyleBase
```

#### VB

```
Public NotInheritable Class GradingCriteria
	Inherits StyleBase
```

#### C++

```
public ref class GradingCriteria sealed : public StyleBase
```

The GradingCriteria type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [CutSlope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8f7d5d94-98c1-1617-9952-2dee7c69a082.htm) | Specifies the cut grade value. |
|  | [CutSlopeFormatType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/57dcc2ed-ef58-735a-0241-58c287bd0fac.htm) | Specifies how the cut slope should be represented. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Distance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/22795dbd-21ec-c0c0-45e5-2c6d12cebb79.htm) | Specifies that the grading projection lines will be extended from the footprint until they are match a specified horizontal distance. |
|  | [DistanceProjectionType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/44e7f668-1302-e07a-9da6-bd68308dd57e.htm) | Specifies the type of projection for the Distance target. |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9855d902-e5a4-06bf-5713-005bbd12d834.htm) | Specifies that the grading projection lines will be extended from the footprint until they reach a specified elevation. |
|  | [ElevationProjectionType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5878f0d8-74d5-54e7-c6ad-def3b98b6d32.htm) | Specifies the type of projection for the Elevation target. |
|  | [FillSlope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2232cef6-18ad-99be-b2b2-c40ad8f90f5e.htm) | Specifies the fill grade value. |
|  | [FillSlopeFormatType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/60ae021c-0cef-62e9-f285-282ebc2404ca.htm) | Specifies how the fill slope should be represented. |
|  | [InteriorCornerOverlap](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/aeef39c1-9e06-927e-8c03-cb028d8da4cb.htm) | Specifies how interior corner projections are cleaned up when the footprint corner has different elevations. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [ProjectionDistance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/59ea1cce-e03f-12d0-ddac-94d6866b3965.htm) | Specifies the fixed distance from the footprint for the projection. |
|  | [ProjectionRelativeElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c53ffb66-be2a-400c-5740-d4acb662bc7f.htm) | Specifies the projection relative elevation. |
|  | [RelativeElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/01c1fbd5-7653-c69b-0607-dac0412c28cf.htm) | Specifies that the grading projection lines will be extended from the footprint until they reach an elevation (depth or height) relative to the footprint. |
|  | [RelativeElevationProjectionType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4637370b-e04c-0f63-4581-16b69ed9ac8e.htm) | Specifies the type of projection for the Relative Elevation target. |
|  | [SearchOrder](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d59ef978-5a9b-c957-8f1b-04073e5cefeb.htm) | Specifies whether to search first for cut or fill slopes in cases where both would work. |
|  | [Slope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5da542c3-d06e-4d5f-00da-130d0b222cdf.htm) | Specifies the grade value. |
|  | [SlopeFormatType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c8303bb9-c211-9342-dd20-4f06c5220e4a.htm) | Specifies how the slope should be represented. |
|  | [SurfaceProjectionType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9626290c-9ea2-8875-993b-efa526ef76f1.htm) | Specifies the type of projection for the Surface target. |
|  | [Target](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e48430d1-d7ef-f764-975d-e1a8b29d8db5.htm) | Specifies the target method for the grading. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e0b61d87-2bc5-c7f3-6891-11c0b93f69dd.htm) | Copy the current grading criteria and add to the grading criteria set as a sibling.  (Overrides [StyleBaseCopyAsSibling(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
